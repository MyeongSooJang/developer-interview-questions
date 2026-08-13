# Spring MVC

## Q. Spring MVC의 동작 흐름을 설명해주세요.

### 답변
Spring MVC는 Front Controller 패턴을 기반으로 한 웹 프레임워크로, DispatcherServlet이 모든 HTTP 요청의 진입점 역할을 합니다.

요청이 들어오면 DispatcherServlet이 HandlerMapping을 통해 어떤 Controller가 처리할지 결정하고, HandlerAdapter로 해당 Controller를 실행합니다.
Controller는 Service → Repository 계층을 거쳐 비즈니스 로직을 처리한 뒤 결과를 반환합니다.

REST API에서는 `@RestController`를 사용해 ViewResolver 없이 바로 JSON으로 응답하고, 서버사이드 렌더링에서는 ViewResolver가 View 이름을 실제 템플릿으로 변환해 응답합니다.

### 꼬리질문

**Q. DispatcherServlet이란 무엇인가요?**

A. DispatcherServlet은 모든 HTTP 요청을 가장 먼저 받아 적절한 Controller로 분배하는 Front Controller입니다.
하나의 진입점에서 요청을 중앙 집중식으로 처리하기 때문에 공통 처리(인증, 로깅 등)를 한 곳에서 관리할 수 있습니다.

**Q. @Controller와 @RestController의 차이는 무엇인가요?**

A. `@Controller`는 반환값을 ViewResolver가 템플릿으로 변환해 HTML을 응답하고, `@RestController`는 `@Controller + @ResponseBody`를 합친 것으로 반환값을 JSON으로 직렬화해 바로 응답합니다.
REST API 개발에서는 `@RestController`를 사용합니다.
