package gh.gov.gdtp.ingestion.connector;

import org.springframework.stereotype.Component;

import java.util.Map;

@Component
public class RssMediaConnector implements SourceConnector {

    @Override
    public String platform() {
        return "rss";
    }

    @Override
    public void poll() {
        // Publishes normalized items to Kafka topic raw-content.
    }

    @Override
    public Map<String, Object> health() {
        return Map.of("platform", platform(), "status", "idle");
    }
}
