# Filter vs Interceptor

## Q. Filter와 Interceptor의 차이는 무엇인가요?

### 답변
Filter는 서블릿 스펙에 정의된 컴포넌트로 DispatcherServlet에 도달하기 전 서블릿 컨테이너 영역에서 동작하고, Interceptor는 Spring이 제공하는 HandlerInterceptor로 DispatcherServlet 내부의 Spring 컨텍스트 영역에서 동작합니다.

요청은 Filter Chain을 먼저 통과한 뒤 DispatcherServlet에 도달하고, DispatcherServlet이 HandlerMapping으로 Controller를 찾은 시점에 Interceptor의 `preHandle`이 호출됩니다.
Filter는 서블릿 컨테이너 레벨이라 어떤 Controller가 요청을 처리할지 알 수 없는 반면, Interceptor는 Spring 컨텍스트 안에 있어 Handler 정보와 다른 Bean에 자유롭게 접근할 수 있습니다.
이 차이 때문에 Filter는 인코딩 처리나 공통 보안 필터링처럼 애플리케이션 전반에 적용되는 처리를 맡고, Interceptor는 인증·인가 검사나 API 로깅처럼 Controller 정보가 필요한 처리를 맡습니다.

Spring Security의 필터 체인이 대표적으로 Filter 기반으로 구현되어 있고, 로그인 여부 확인처럼 요청 자체를 막아야 하는 로직은 Filter로, 컨트롤러 진입 전후의 부가 처리는 Interceptor로 구현하는 것이 일반적입니다.
다만 두 방식 모두 과하게 사용하면 요청 흐름을 추적하기 어려워지므로, 꼭 필요한 공통 관심사에만 적용하는 것이 좋습니다.

### 꼬리질문

**Q. DelegatingFilterProxy는 무엇인가요?**

A. 서블릿 컨테이너는 Spring 컨테이너의 Bean을 직접 알지 못하기 때문에, `DelegatingFilterProxy`가 서블릿 Filter로 먼저 등록된 뒤 실제 처리는 Spring 컨텍스트 안의 Bean에 위임하는 역할을 합니다.
Spring Security의 필터 체인도 이 방식으로 서블릿 컨테이너와 Spring 컨텍스트를 연결합니다.

**Q. Interceptor의 preHandle, postHandle, afterCompletion은 각각 언제 호출되나요?**

A. `preHandle`은 Controller 실행 전에, `postHandle`은 Controller 실행 후 View 렌더링 전에, `afterCompletion`은 View 렌더링까지 모두 끝난 뒤에 호출됩니다.
예외가 발생해 요청 처리가 중간에 실패해도 `afterCompletion`은 항상 호출되기 때문에 로깅이나 리소스 정리에 주로 사용됩니다.
