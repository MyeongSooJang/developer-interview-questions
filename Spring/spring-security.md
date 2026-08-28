# Spring Security

## Q. Spring Security의 동작 흐름을 설명해주세요.

### 답변
Spring Security는 Spring 애플리케이션의 인증(Authentication)과 인가(Authorization)를 담당하는 보안 프레임워크로, FilterChain 구조로 요청을 가로채 처리합니다.

모든 요청은 FilterChainProxy를 거쳐 SecurityFilterChain의 여러 필터를 순서대로 통과합니다.
인증 필터가 사용자의 자격증명을 검증하면 Authentication 객체를 생성해 SecurityContextHolder에 저장하고, 이후 AuthorizationFilter가 SecurityContext에 담긴 권한 목록을 확인해 해당 자원에 접근 가능한지 결정합니다.

세션 방식은 서버가 SecurityContext를 세션에 저장해 매 요청마다 세션에서 불러오는 반면, JWT 방식은 서버가 상태를 저장하지 않는 대신 매 요청마다 JwtAuthenticationFilter에서 토큰을 검증해 Authentication 객체를 SecurityContextHolder에 새로 구성합니다.
JWT 방식은 서버 확장성이 높지만, 토큰 탈취 시 만료 전까지 무효화가 어렵기 때문에 Access Token 만료 시간을 짧게 설정하고 Refresh Token으로 재발급하는 방식을 함께 사용합니다.

### 꼬리질문

**Q. 인증(Authentication)과 인가(Authorization)의 차이는 무엇인가요?**

A. 인증은 요청한 사람이 누구인지 신원을 확인하는 과정이고, 인가는 인증된 사용자가 특정 자원에 접근할 권한이 있는지 확인하는 과정입니다.
Spring Security에서는 인증이 먼저 완료된 후, SecurityContext에 저장된 권한 목록을 기반으로 인가를 처리합니다.

**Q. JWT 방식에서 필터는 구체적으로 어떻게 동작하나요?**

A. 클라이언트가 요청 시 Authorization 헤더에 JWT를 담아 보내면, JwtAuthenticationFilter가 토큰을 꺼내 서명과 만료 여부를 검증합니다.
검증에 성공하면 토큰에서 사용자 정보와 권한을 꺼내 Authentication 객체를 생성하고 SecurityContextHolder에 저장해, 이후 컨트롤러에서 현재 사용자 정보를 사용할 수 있게 합니다.

**Q. SecurityContextHolder는 어떻게 동작하나요?**

A. SecurityContextHolder는 ThreadLocal을 기반으로 동작해, 같은 스레드 안에서라면 어디서든 SecurityContext에 접근할 수 있습니다.
요청 처리가 끝나면 SecurityContextHolder를 자동으로 비워 다음 요청에 이전 인증 정보가 남지 않도록 합니다.
