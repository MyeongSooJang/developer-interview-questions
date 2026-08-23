# 개발자 면접 질문 리스트

Java 백엔드 개발자 취업 면접을 준비하기 위한 질문 저장소입니다.


## Categories

### Java (14)

- [자바가 컴파일되는 과정을 설명해주세요.](Java/compile.md)
- [equals()와 hashCode()를 같이 재정의하는 이유는 무엇인가요?](Java/equals-hashcode.md)
- [Java의 예외 종류에는 어떤 것들이 있고 무슨 차이가 있나요?](Java/exception.md)
- [GC(Garbage Collection)란 무엇인가요?](Java/gc.md)
- [제네릭(Generic)이란 무엇이고, 왜 사용하나요?](Java/generic.md)
- [불변 객체란 무엇인지 설명해주세요.](Java/immutable.md)
- [인터페이스와 추상 클래스의 차이점에 대해 설명해주세요.](Java/interface-abstract.md)
- [JVM이란 무엇인가요?](Java/jvm.md)
- [자바의 메모리 영역에는 뭐가 있는지 설명해주세요.](Java/memory.md)
- [OOP란 무엇인가요?](Java/oop.md)
- [오버로딩과 오버라이딩의 차이는 무엇인가요?](Java/overloading-overriding.md)
- [static 키워드에 대해 설명해주세요.](Java/static.md)
- [String, StringBuffer, StringBuilder의 차이에 대해 설명해주세요.](Java/string.md)
- [Wrapper Class란 무엇이며, Boxing과 Unboxing은 무엇인지 설명해주세요.](Java/wrapper-class.md)

### Spring (7)

- [AOP란 무엇인가요?](Spring/aop.md)
- [Filter와 Interceptor의 차이는 무엇인가요?](Spring/filter-interceptor.md)
- [IoC와 DI란 무엇인가요?](Spring/ioc-di.md)
- [Spring Bean이란 무엇인가요?](Spring/spring-bean.md)
- [Spring Boot란 무엇이며, Spring Framework와 어떤 차이가 있나요?](Spring/spring-boot.md)
- [Spring MVC의 동작 흐름을 설명해주세요.](Spring/spring-mvc.md)
- [@Transactional이란 무엇인가요?](Spring/transactional.md)

### JPA (3)

- [JPA란 무엇인가요?](JPA/jpa-orm.md)
- [N+1 문제란 무엇인가요?](JPA/n-plus-one.md)
- [영속성 컨텍스트(Persistence Context)란 무엇인가요?](JPA/persistence-context.md)

### DB (8)

- [DDL, DML, DCL에 대해 설명해주세요.](DB/DDL-DML-DCL.md)
- [INNER JOIN과 OUTER JOIN의 차이는 무엇인가요?](DB/JOIN.md)
- [DB Lock이란 무엇이며, 어떤 종류가 있나요?](DB/Lock.md)
- [PK와 FK는 각각 무엇인가요?](DB/PK-FK-UK-CK.md)
- [RDBMS와 NoSQL의 차이는 무엇인가요?](DB/RDBMS-NoSQL.md)
- [인덱스(Index)란 무엇인가요? 어떤 경우에 인덱스를 사용해야 할까요?](DB/인덱스.md)
- [정규화란 무엇인가요?](DB/정규화-역정규화.md)
- [트랜잭션이란 무엇인가요?](DB/트랜잭션.md)

### 알고리즘 및 자료구조 (4)

- [ArrayList와 LinkedList의 차이를 설명해주세요.](알고리즘-및-자료구조/array-vs-linkedlist.md)
- [HashMap이 무엇인지 설명해주세요.](알고리즘-및-자료구조/hashmap.md)
- [Stack과 Queue의 차이를 설명해주세요.](알고리즘-및-자료구조/stack-queue.md)
- [시간복잡도란 무엇인가요?](알고리즘-및-자료구조/time-complexity.md)

### 기본 CS (12)

- [CORS란 무엇인가요?](기본-CS/CORS.md)
- [OSI 7계층이란 무엇인가요?](기본-CS/OSI-7계층.md)
- [TCP와 UDP의 차이점은 무엇인가요?](기본-CS/TCPUDP.MD)
- [쿠키, 세션, JWT의 차이를 설명해주세요.](기본-CS/cookie-session-jwt.md)
- [데드락(Deadlock)이란 무엇인가요?](기본-CS/deadlock.md)
- [팩토리 패턴이란 무엇인가요?](기본-CS/factory.md)
- [HTTP와 HTTPS의 차이를 설명해주세요.](기본-CS/http-https.md)
- [GET과 POST의 차이를 설명해주세요.](기본-CS/http-method.md)
- [Mutex와 Semaphore의 차이를 설명해주세요.](기본-CS/mutex-semaphore.md)
- [프로세스와 스레드의 차이를 설명해주세요.](기본-CS/process-thread.md)
- [싱글톤 패턴이란 무엇인가요?](기본-CS/singleton.md)
- [https://www.google.com 접속 시 일어나는 과정은 무엇인가요?](기본-CS/구글-접속-과정.md)

## Question Template

```md
# 주제

## Q. 질문 내용

### 답변
[① 한 줄 정의 — 핵심 키워드를 자연스럽게 포함]

[② 이유/원리 — 왜 필요한지, 어떻게 동작하는지]

[③ 실무 연결 — 실제 사용 방식, 연관 개념, 트레이드오프]

### 꼬리질문

**Q. 예상 꼬리질문 1**

A. 답변

**Q. 예상 꼬리질문 2**

A. 답변
```

## Writing Rules

- 질문 제목은 `## Q.`로 시작합니다.
- 답변은 3단락 구조로 작성합니다: ① 정의 → ② 이유/원리 → ③ 실무 연결
- 핵심 기술 키워드(commit, rollback 등)는 별도 섹션 없이 ① 정의 단락에 자연스럽게 포함합니다.
- 답변 전체 길이는 소리내어 읽었을 때 30초~1분 분량을 목표로 합니다.
- 꼬리질문은 `**Q. 질문**` / `A. 답변` 형식으로 작성하고, 질문과 답변 사이에 빈 줄을 넣습니다.
- 실제로 찾아본 면접 질문이 있을 때만 관련 파일을 새로 만들고 정리합니다.
- README 질문 수는 `python update-readme.py`로 자동 업데이트합니다.
