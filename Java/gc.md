# GC (Garbage Collection)

## Q. GC(Garbage Collection)란 무엇인가요?

### 답변
GC는 JVM이 힙 메모리에서 더 이상 참조되지 않는 객체의 메모리를 자동으로 회수하는 메커니즘입니다.

힙을 Young Generation과 Old Generation으로 나눠 관리하며, 단명 객체는 Minor GC로 빠르게 처리하고 오래 살아남은 객체는 Old 영역으로 이동시켜 Major GC로 처리합니다.

덕분에 개발자가 메모리를 직접 관리하지 않아도 되지만, GC 실행 중에는 모든 스레드가 멈추는 Stop-the-World가 발생해 애플리케이션 지연의 원인이 되기도 합니다.

### 꼬리질문

**Q. GC의 동작 과정을 자세히 설명해주세요.**

A. 새 객체는 Eden 영역에 생성되고, Eden이 가득 차면 Minor GC가 실행됩니다.
살아남은 객체는 Survivor 영역을 거쳐 일정 횟수 이상 살아남으면 Old Generation으로 승격되고, Old Generation이 가득 차면 Major GC가 실행됩니다.
Minor GC는 STW가 짧지만, Major GC는 힙 전체를 대상으로 해 STW가 길어 응답 지연에 직접 영향을 줍니다.

