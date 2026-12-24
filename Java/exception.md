# Java 예외 종류

## Q. Java의 예외 종류에는 어떤 것들이 있고 무슨 차이가 있나요?

- 질문 유형: 06. 나열

**모범답안**

자바의 예외는 컴파일러가 처리를 강제하는지에 따라 **체크 예외**와 **언체크 예외**로 나뉩니다.
체크 예외는 `RuntimeException`을 제외한 `Exception`의 하위 타입으로, `IOException`처럼 `try-catch`나 `throws`로 처리해야 컴파일됩니다.
반면 언체크 예외는 `RuntimeException`의 하위 타입으로, `NullPointerException`처럼 주로 코드 실수 때문에 발생합니다.
이와 별도로 `Throwable` 아래에는 `OutOfMemoryError` 같은 **Error**도 있습니다.
Error도 처리를 강제하지 않는데, 애플리케이션에서 복구하기 어려운 문제라 보통 잡지 않습니다.

**핵심 키워드**

- Throwable
- 체크 예외
- 언체크 예외
- RuntimeException
- Error

### 꼬리질문

**Q. throw와 throws의 차이는 무엇인가요?**

A. `throw`는 메서드 안에서 예외 객체를 직접 발생시킬 때 사용합니다.
`throws`는 메서드 선언부에 붙여, 이 메서드가 던질 수 있는 예외를 호출자에게 알릴 때 사용합니다.

**Q. try-with-resources는 무엇인가요?**

A. `try` 괄호 안에 선언한 자원을 블록이 끝날 때 자동으로 닫아주는 문법입니다.
`AutoCloseable`을 구현한 객체에 사용할 수 있고, `finally`에서 직접 닫는 것보다 코드가 간결하고 누락 위험이 적습니다.
