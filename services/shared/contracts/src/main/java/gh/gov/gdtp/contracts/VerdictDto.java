package gh.gov.gdtp.contracts;

import com.fasterxml.jackson.annotation.JsonInclude;
import jakarta.validation.constraints.DecimalMax;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;

import java.util.List;
import java.util.UUID;

@JsonInclude(JsonInclude.Include.NON_NULL)
public record VerdictDto(
        @NotNull VerdictLabel label,
        @DecimalMin("0.0") @DecimalMax("1.0") double fakeProbability,
        @DecimalMin("0.0") @DecimalMax("1.0") double confidence,
        @DecimalMin("0.0") @DecimalMax("1.0") double explanationScore,
        @NotNull List<VerdictReasonDto> reasons,
        String policyVersion,
        String modelBundleVersion
) {
    public record VerdictReasonDto(
            @NotBlank String code,
            @NotBlank String summary,
            double weight
    ) {
    }

    public record CaseDetailDto(
            UUID caseId,
            String status,
            VerdictDto verdict
    ) {
    }
}
