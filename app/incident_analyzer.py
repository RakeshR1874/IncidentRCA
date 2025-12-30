from main import CaseProcessor


def generate_explanation(item):
    return (
        f"{item['node']} is identified as a likely root cause "
        f"with {item['confidence_pct']}% confidence due to "
        f"significant correlated metric deviations propagating "
        f"through the dependency graph."
    )


class IncidentAnalyzer:
    def __init__(
        self,
        dataset: str = "dataset_b",
        graph_builder: str = "structural",
        metric_filters=["nonzero"],
        graph_filters=["pearson"],
        ranker: str = "latentregressor"
    ):
        self.processor = CaseProcessor(
            dataset=dataset,
            graph_builder=graph_builder,
            metric_filters=metric_filters,
            graph_filters=graph_filters,
            ranker=ranker
        )

    def analyze(self, case_id: str):
        rank_result, metrics = self.processor.process_case(case_id)

        output = []
        for r in rank_result:
            output.append({
                "node": r.node.key,
                "type": r.node.kind,
                "score": float(r.score),
            })

        max_score = max(item["score"] for item in output) if output else 0.0

        for item in output:
            raw_conf = item["score"] / max_score if max_score > 0 else 0.0
            item["confidence"] = round(raw_conf, 4)
            item["confidence_pct"] = round(raw_conf * 100, 2)

        output = sorted(output, key=lambda x: x["confidence"], reverse=True)[:5]

        for item in output:
            item["explanation"] = generate_explanation(item)

        return {
            "case_id": case_id,
            "root_causes": output
        }
