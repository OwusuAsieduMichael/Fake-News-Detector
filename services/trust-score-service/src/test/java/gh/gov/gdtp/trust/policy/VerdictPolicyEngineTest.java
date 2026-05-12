package gh.gov.gdtp.trust.policy;

import gh.gov.gdtp.contracts.VerdictLabel;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

class VerdictPolicyEngineTest {

    private final VerdictPolicyEngine engine = new VerdictPolicyEngine();

    @Test
    void breakingNewsWithoutTier0StaysUnverifiedOrWeaker() {
        VerdictLabel result = engine.apply(
                VerdictLabel.VERIFIED_FALSE,
                true,
                false,
                true,
                false
        );
        assertEquals(VerdictLabel.UNVERIFIED, result);
    }

    @Test
    void electionAutomatedCannotPublishVerifiedFalse() {
        VerdictLabel result = engine.apply(
                VerdictLabel.VERIFIED_FALSE,
                false,
                true,
                true,
                true
        );
        assertEquals(VerdictLabel.LIKELY_FALSE, result);
    }
}
