# String, StringBuffer, StringBuilder

## Q. String, StringBuffer, StringBuilder의 차이에 대해 설명해주세요.

- 질문 유형: 02. 비교

**모범답안**

가장 큰 차이는 **가변성**과 **동기화** 여부입니다.
`String`은 **불변 객체**라서 수정할 때마다 새 객체가 만들어지고, 이 때문에 메모리와 GC 비용이 늘 수 있습니다.
반면 `StringBuilder`와 `StringBuffer`는 **가변 객체**로, 내부 버퍼를 직접 수정합니다.
둘 중 `StringBuffer`는 메서드가 동기화되어 있어 **스레드 안전**하지만, 그만큼 비용이 듭니다.
따라서 값이 거의 바뀌지 않으면 `String`, 자주 조립하면 `StringBuilder`, 여러 스레드가 같은 버퍼를 수정하면 `StringBuffer`를 선택합니다.

**핵심 키워드**

- 불변 객체
- 가변 객체
- 내부 버퍼
- 동기화
- 스레드 안전

### 꼬리질문

**Q. String Constant Pool은 무엇인가요?**

A. 문자열 리터럴을 모아두고, 같은 내용이면 하나의 객체를 재사용하는 저장 공간입니다.
`String`이 불변이기 때문에 여러 곳에서 공유해도 안전합니다.

**Q. 문자열 리터럴과 new String()의 차이는 무엇인가요?**

A. 리터럴은 String Constant Pool의 객체를 재사용합니다.
반면 `new String()`은 내용이 같아도 Heap에 새 객체를 만들기 때문에, `==`로 비교하면 `false`가 나옵니다.
