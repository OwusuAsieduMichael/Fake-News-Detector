package gh.gov.gdtp.trust.api;

import gh.gov.gdtp.contracts.VerdictDto;
import gh.gov.gdtp.contracts.VerdictLabel;
import gh.gov.gdtp.trust.policy.VerdictPolicyEngine;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/internal/v1")
public class TrustScoreController {

    private final VerdictPolicyEngine policyEngine = new VerdictPolicyEngine();

    @Value("${gdtp.policy.version}")
    private String policyVersion;

    @PostMapping("/score")
    public VerdictDto score(@RequestBody Map<String, Object> request) {
        VerdictLabel proposed = VerdictLabel.valueOf(String.valueOf(request.getOrDefault("proposed", "UNVERIFIED")));
        boolean breakingClaim = Boolean.TRUE.equals(request.get("breakingClaim"));
        boolean tier0Corroboration = Boolean.TRUE.equals(request.get("tier0Corroboration"));
        boolean automatedOnly = Boolean.TRUE.equals(request.getOrDefault("automatedOnly", true));
        boolean electionTagged = Boolean.TRUE.equals(request.get("electionTagged"));

        VerdictLabel label = policyEngine.apply(
                proposed,
                breakingClaim,
                tier0Corroboration,
                automatedOnly,
                electionTagged
        );

        double fakeProbability = switch (label) {
            case VERIFIED_FALSE -> 0.95;
            case LIKELY_FALSE -> 0.85;
            case UNVERIFIED -> 0.5;
            case LIKELY_TRUE -> 0.2;
            case VERIFIED_TRUE -> 0.05;
        };

        return new VerdictDto(
                label,
                fakeProbability,
                0.72,
                0.8,
                List.of(new VerdictDto.VerdictReasonDto(
                        "POLICY_APPLIED",
                        "Verdict capped by national trust policy for breaking or sensitive claims.",
                        1.0
                )),
                policyVersion,
                "trust-stub-0.1.0"
        );
    }
}
