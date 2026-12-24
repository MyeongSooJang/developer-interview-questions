# 자바 메모리 영역

## Q. 자바의 메모리 영역에는 뭐가 있는지 설명해주세요.

- 질문 유형: 06. 나열

**모범답안**

JVM의 **런타임 데이터 영역**은 스레드가 공유하는 영역과 스레드마다 따로 가지는 영역으로 나뉩니다.
공유 영역 중 **Method Area**에는 클래스의 구조와 메서드 정보가 저장됩니다.
**Heap**에는 객체와 배열이 저장되고, GC가 관리합니다.
스레드별 **Stack**에는 메서드를 호출할 때마다 스택 프레임이 쌓여, 지역 변수와 매개변수를 보관합니다.
이 밖에 실행 중인 명령어 주소를 담는 **PC Register**와, 네이티브 메서드를 위한 **Native Method Stack**이 있습니다.

**핵심 키워드**

- Method Area
- Heap
- Stack
- PC Register
- Native Method Stack

### 꼬리질문

**Q. Stack과 Heap의 차이는 무엇인가요?**

A. Stack의 데이터는 메서드가 끝나면 프레임과 함께 바로 사라지지만, Heap의 객체는 GC가 회수할 때까지 남습니다.
또 Stack이 넘치면 `StackOverflowError`, Heap이 부족하면 `OutOfMemoryError`가 발생합니다.

**Q. 스레드 간에 메모리를 공유하면 어떤 문제가 생기나요?**

A. 여러 스레드가 Heap의 같은 객체를 동시에 수정하면 값이 꼬이는 경쟁 상태가 생길 수 있습니다.
이런 경우에는 `synchronized` 같은 동기화가 필요합니다.

**Q. Java 8에서 PermGen은 어떻게 바뀌었나요?**

A. HotSpot JVM은 PermGen을 없애고, 클래스 메타데이터를 네이티브 메모리를 사용하는 Metaspace에 저장합니다.
static 변수는 Metaspace가 아니라 Heap에 있는 `Class` 객체 쪽에 저장됩니다.
