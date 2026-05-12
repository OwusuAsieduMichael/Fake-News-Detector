package gh.gov.gdtp.contracts;

public enum VerdictLabel {
    VERIFIED_FALSE("verified_false"),
    LIKELY_FALSE("likely_false"),
    UNVERIFIED("unverified"),
    LIKELY_TRUE("likely_true"),
    VERIFIED_TRUE("verified_true");

    private final String apiValue;

    VerdictLabel(String apiValue) {
        this.apiValue = apiValue;
    }

    public String apiValue() {
        return apiValue;
    }
}
