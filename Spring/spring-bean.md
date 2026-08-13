# Spring Bean

## Q. Spring Bean이란 무엇인가요?

### 답변
Spring Bean은 Spring Container가 생성하고 관리하는 객체로, `@Component` 계열 어노테이션을 통한 컴포넌트 스캔이나 `@Configuration` 클래스 안의 `@Bean` 메서드로 등록됩니다.

기본 스코프는 Singleton으로, 컨테이너당 인스턴스가 하나만 생성되어 여러 곳에서 주입받아도 같은 객체를 공유합니다.
생명주기는 생성 → 의존성 주입 → 초기화 콜백 → 사용 → 소멸 콜백 순으로 진행됩니다.

Singleton이 기본이므로 Bean은 무상태(stateless)로 설계해야 합니다.
여러 스레드가 동시에 같은 인스턴스를 사용하기 때문에, 필드에 상태를 저장하면 동시성 문제가 발생할 수 있습니다.

### 꼬리질문

**Q. Bean 등록 방법에는 어떤 것들이 있나요?**

A. 컴포넌트 스캔 방식은 `@Component`, `@Service`, `@Repository`, `@Controller` 어노테이션을 붙이면 Spring이 자동으로 감지해 Bean으로 등록합니다.
직접 등록 방식은 `@Configuration` 클래스 안에 `@Bean` 메서드를 작성하는 방법으로, 외부 라이브러리처럼 소스 코드를 수정할 수 없는 경우에 주로 사용합니다.

**Q. Bean 스코프 종류에는 어떤 것들이 있나요?**

A. 기본값인 Singleton은 컨테이너당 인스턴스가 하나로 고정되고, Prototype은 주입받을 때마다 새 인스턴스가 생성됩니다.
웹 환경에서는 HTTP 요청마다 새 인스턴스를 만드는 Request 스코프와, 세션 단위로 유지되는 Session 스코프도 있습니다.

