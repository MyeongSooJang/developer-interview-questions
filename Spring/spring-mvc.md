# Spring MVC

## Q. Spring MVC의 동작 흐름을 설명해주세요.

### 답변
Spring MVC는 Front Controller 패턴을 기반으로 한 웹 프레임워크로, 
DispatcherServlet이 모든 HTTP 요청의 진입점 역할을 합니다.

요청이 들어오면 DispatcherServlet이 HandlerMapping을 통해 어떤 Controller가 처리할지 결정하고, 
HandlerAdapter로 해당 Controller를 실행합니다.
Controller는 Service → Repository 계층을 거쳐 비즈니스 로직을 처리한 뒤 결과를 반환합니다.

REST API에서는 `@RestController`를 사용해 ViewResolver 없이 바로 JSON으로 응답하고, 
서버사이드 렌더링에서는 ViewResolver가 View 이름을 실제 템플릿으로 변환해 응답합니다.

### 꼬리질문

**Q. HandlerMapping과 HandlerAdapter의 역할은 어떻게 다른가요?**

A. HandlerMapping은 요청 URL을 어떤 Controller가 처리할지 찾아 결정하는 역할이고, HandlerAdapter는 찾아낸 Controller를 실제로 실행시키는 역할입니다.
역할을 이렇게 분리해 둔 덕분에 `@Controller` 기반이든 다른 방식으로 구현된 핸들러든 DispatcherServlet이 동일한 방식으로 처리할 수 있습니다.

**Q. @Controller와 @RestController의 차이는 무엇인가요?**

A. `@Controller`는 반환값을 ViewResolver가 템플릿으로 변환해 HTML을 응답하고, 
`@RestController`는 `@Controller + @ResponseBody`를 합친 것으로 반환값을 JSON으로 직렬화해 바로 응답합니다.
REST API 개발에서는 `@RestController`를 사용합니다.
