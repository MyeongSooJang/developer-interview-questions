# Promise와 async/await

## Q. Promise와 async/await에 대해 설명해주세요.

- 질문 유형: 01. 정의·필요성

**모범답안**

**Promise**는 비동기 작업의 완료나 실패를 나타내는 객체이고, **async/await**는 Promise를 동기 코드처럼 읽히게 작성하는 문법입니다.
Promise는 대기, 이행, 거부 세 가지 상태를 가지고, `then`으로 연결할 수 있어 **콜백 지옥**을 줄일 수 있습니다.
`async` 함수는 항상 Promise를 반환하고, `await`는 결과가 나올 때까지 그 함수의 실행만 잠시 멈춥니다.
에러는 `try-catch`로 처리할 수 있어서 흐름을 파악하기 쉽습니다.

**핵심 키워드**

- Promise 상태
- 콜백 지옥
- async/await
- try-catch

### 꼬리질문

**Q. 서로 독립적인 비동기 작업이 여러 개면 어떻게 처리하나요?**

A. 하나씩 `await`하면 순차 실행이 되어 시간이 더 걸립니다.
작업을 먼저 모두 시작해 두고 `Promise.all`로 한꺼번에 기다리면 전체 시간을 줄일 수 있습니다.

**Q. Promise.all과 Promise.allSettled의 차이는 무엇인가요?**

A. `Promise.all`은 하나라도 거부되면 바로 거부됩니다.
`Promise.allSettled`는 성공과 실패에 상관없이 모두 끝날 때까지 기다린 뒤 각각의 결과를 알려줍니다.
