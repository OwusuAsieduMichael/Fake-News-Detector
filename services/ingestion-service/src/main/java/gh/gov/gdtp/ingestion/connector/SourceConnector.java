package gh.gov.gdtp.ingestion.connector;

import java.util.Map;

public interface SourceConnector {
    String platform();

    void poll();

    Map<String, Object> health();
}
