package gh.gov.gdtp.trust.policy;

import gh.gov.gdtp.contracts.VerdictLabel;

/**
 * Applies conservative labeling so breaking stories are not auto-labeled verified false.
 */
public final class VerdictPolicyEngine {

    public VerdictLabel apply(
            VerdictLabel proposed,
            boolean breakingClaim,
            boolean tier0Corroboration,
            boolean automatedOnly,
            boolean electionTagged
    ) {
        VerdictLabel label = proposed;

        if (breakingClaim && !tier0Corroboration) {
            label = cap(label, VerdictLabel.UNVERIFIED);
        }

        if (automatedOnly) {
            if (electionTagged) {
                label = cap(label, VerdictLabel.LIKELY_FALSE);
            }
            if (isVerified(label)) {
                label = cap(label, VerdictLabel.LIKELY_FALSE);
            }
        }

        if (label == VerdictLabel.VERIFIED_FALSE && !tier0Corroboration && automatedOnly) {
            label = VerdictLabel.LIKELY_FALSE;
        }

        return label;
    }

    private static boolean isVerified(VerdictLabel label) {
        return label == VerdictLabel.VERIFIED_FALSE || label == VerdictLabel.VERIFIED_TRUE;
    }

    private static VerdictLabel cap(VerdictLabel current, VerdictLabel ceiling) {
        if (severity(current) > severity(ceiling)) {
            return ceiling;
        }
        return current;
    }

    private static int severity(VerdictLabel label) {
        return switch (label) {
            case VERIFIED_FALSE -> 5;
            case LIKELY_FALSE -> 4;
            case UNVERIFIED -> 3;
            case LIKELY_TRUE -> 2;
            case VERIFIED_TRUE -> 1;
        };
    }
}
