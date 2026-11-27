Service:login-api (Tier 0 Critical Authentication Service)
Owner: Identify & Platform SRE
Critical Journeys: User Login, MFA Verification, Token Refreash

Availability SLI: Ratio of non-5xx responses to valid requests (excluding/healthz).
Latency SLI: Ratio of valid requests completing in < 250ms (login/refresh) and < 400ms (MFA).

Availability Target:99.95% (Error Budget: 0.05% or ~21.6 mins/month)
Latency Target (p95): 99.0% < 250ms (Error Budget:1.0%)
Latency Target (p99): 99.9% <750ms (Error Budget: 0.1%)

> 50% remaining: Normal release and chaos testing allowed.
20% - 50% remaining: Canary rollouts required; prioritize reliability fixes.
< 20% remaining: Halt non-critical features;
0% (Exhausted): Strict deployment freeze until budget recovers above 20%.

P1 Page (Fast Burn): 14.4x burn rate (2% budget lost in 1h, 5m short window).
P1 Page (Medium Burn): 6.0x brun rate (5% budget lost in 6h, 30m short window).
P2 Ticket (Slow Burn): 1.0x burn rate (10% budget lost in 3h, 6h short window).

Primary DB (Hard): Read replicas  for tokens checks; 100ms query timeout.
Redis Cache (Soft): Fail-open on non-critical rate limits; local JWKS cache.
SMS Provider (Hard/MFA): Auto-failover to backup gateway; TOTP/Passkey fallback.
