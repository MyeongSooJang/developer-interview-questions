# Stack / Queue

## Q. Stack과 Queue의 차이를 설명해주세요.

### 답변
Stack은 LIFO(Last In First Out) 구조로 마지막에 들어온 데이터가 먼저 나오고, Queue는 FIFO(First In First Out) 구조로 먼저 들어온 데이터가 먼저 나옵니다.

Stack은 가장 최근 상태를 먼저 꺼내야 하는 경우에 사용하고, Queue는 순서대로 처리해야 하는 경우에 사용합니다.
대표적으로 Stack은 브라우저 뒤로가기(방문 기록을 쌓고 pop으로 꺼냄), Queue는 Kafka 같은 메시지 큐처럼 순서대로 처리해야 하는 작업에 활용됩니다.

Deque(덱)은 양쪽 끝에서 삽입·삭제가 모두 가능한 구조로, Stack과 Queue를 합친 형태입니다.

### 꼬리질문

**Q. Java에서 Stack과 Queue를 어떻게 선언하나요?**

A. Stack은 `new Stack<>()`으로 생성하고, Queue는 `new LinkedList<>()`로 생성합니다.
다만 Java 공식 문서에서는 Stack 대신 `ArrayDeque`를 사용하도록 권장하는데, Stack 클래스는 동기화 처리가 되어 있어 단일 스레드 환경에서는 불필요한 성능 오버헤드가 발생하기 때문입니다.
