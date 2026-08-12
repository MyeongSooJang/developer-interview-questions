# Spring Framework & Spring Boot

## Q. Spring Boot란 무엇이며, Spring Framework와 어떤 차이가 있나요?

### 답변
Spring Framework는 IoC 컨테이너와 DI를 핵심으로 하는 Java 애플리케이션 개발 프레임워크이고, 
Spring Boot는 이를 기반으로 자동 설정과 내장 서버를 더해 개발 생산성을 높인 프레임워크입니다.

Spring Framework는 빈과 의존성을 개발자가 XML이나 Java Config로 직접 설정해야 했습니다.
Spring Boot는 `@SpringBootApplication` 안의 `@EnableAutoConfiguration`이 클래스패스를 스캔해 필요한 빈을 자동으로 등록하고, 
Starter 의존성으로 관련 라이브러리를 묶어 제공해 이 복잡함을 해결했습니다.

내장 Tomcat 덕분에 별도 서버 설치 없이 jar 파일 하나로 실행·배포할 수 있어 REST API나 마이크로서비스 개발에 주로 사용됩니다.
반면 자동 설정이 과도하게 적용되면 의도치 않은 빈이 등록될 수 있어, 필요에 따라 설정을 명시적으로 오버라이드해야 하는 경우도 있습니다.

### 꼬리질문

**Q. @SpringBootApplication은 어떤 역할을 하나요?**

A. `@SpringBootApplication`은 `@Configuration`, `@ComponentScan`, `@EnableAutoConfiguration` 세 어노테이션을 합친 것입니다.
`@ComponentScan`이 컴포넌트를 탐색하고, `@EnableAutoConfiguration`이 클래스패스 기반으로 필요한 빈을 자동 등록합니다.

**Q. 자동 설정은 구체적으로 어떻게 동작하나요?**

A. 클래스패스에 특정 라이브러리가 있으면 `@EnableAutoConfiguration`이 이를 감지해 관련 빈을 자동으로 등록합니다.
예를 들어 `spring-boot-starter-web`이 있으면 DispatcherServlet과 내장 Tomcat이 자동으로 설정됩니다.
개발자가 직접 설정하면 자동 설정보다 우선 적용되어 필요한 부분만 오버라이드할 수 있습니다.
