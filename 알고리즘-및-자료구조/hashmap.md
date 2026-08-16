# HashMap

## Q. HashMap이 무엇인지 설명해주세요.

### 답변
HashMap은 키-값(Key-Value) 형태로 데이터를 저장하는 자료구조로, 내부적으로 배열(bucket 배열)과 해시 함수를 사용합니다.

데이터를 저장할 때 키를 해시 함수로 변환해 해시값을 구하고, 그 해시값으로 bucket 위치를 결정한 뒤 해당 bucket에 저장합니다.
조회할 때도 키만 있으면 같은 계산으로 위치를 바로 찾아가기 때문에 평균 시간복잡도가 O(1)입니다.

다만 서로 다른 키가 같은 bucket에 배정되는 해시 충돌이 발생하면 성능이 저하될 수 있어, Java는 이를 별도로 처리하는 방식을 사용합니다.

### 꼬리질문

**Q. 해시 충돌이란 무엇이고 Java HashMap은 어떻게 해결하나요?**

A. 해시 충돌은 서로 다른 키가 같은 bucket 위치로 계산되는 현상입니다.
Java HashMap은 Separate Chaining 방식으로 해결하는데, 충돌이 나면 같은 bucket 안에 LinkedList로 연결해서 쌓습니다.
Java 8부터는 한 bucket에 8개 이상 쌓이면 LinkedList를 Red-Black Tree로 전환해 O(n)에서 O(log n)으로 성능을 개선합니다.

**Q. HashMap의 시간복잡도가 항상 O(1)인가요?**

A. 평균적으로는 O(1)이지만, 해시 충돌이 많아질수록 한 bucket에 데이터가 쌓여 O(n)까지 저하될 수 있습니다.
Java 8 이후에는 충돌이 많은 bucket을 Tree로 전환해 최악의 경우에도 O(log n)을 보장합니다.
