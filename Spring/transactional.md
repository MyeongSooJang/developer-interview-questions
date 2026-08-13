# @Transactional

## Q. @Transactional이란 무엇인가요?

### 답변
`@Transactional`은 Spring이 AOP를 이용해 트랜잭션의 시작·커밋·롤백을 자동으로 관리해주는 어노테이션입니다.

메서드가 시작되면 트랜잭션을 시작하고, 정상 종료 시 commit합니다.
RuntimeException 같은 unchecked 예외가 발생하면 rollback하지만, IOException 같은 checked 예외는 기본적으로 rollback하지 않습니다.

주로 Service 레이어에 붙이며, checked 예외도 rollback하려면 `@Transactional(rollbackFor = Exception.class)`로 명시해야 합니다.

### 꼬리질문

**Q. checked Exception은 왜 기본적으로 rollback하지 않나요?**

A. checked Exception은 개발자가 예상하고 처리할 수 있는 예외로 간주하기 때문입니다.
파일 읽기 실패처럼 복구 가능한 상황에서 무조건 rollback하면 의도치 않은 동작이 생길 수 있어, Spring은 RuntimeException만 rollback 기본값으로 설정했습니다.

**Q. @Transactional의 propagation(전파 레벨)이란 무엇인가요?**

A. 트랜잭션이 이미 존재할 때 새 메서드를 호출하면 기존 트랜잭션에 합류할지, 새로 시작할지를 결정하는 옵션입니다.
기본값인 `REQUIRED`는 기존 트랜잭션이 있으면 합류하고 없으면 새로 시작합니다.
