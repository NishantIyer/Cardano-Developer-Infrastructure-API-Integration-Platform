BENCHMARK_QUERIES = {
    'sync_time': 'Measure initial node sync duration under varied storage profiles',
    'api_latency': 'Measure p50/p95/p99 latency across query-heavy workloads',
    'submission_path': 'Measure tx submission to confirmation timeline',
}


def list_benchmark_queries() -> list[dict[str, str]]:
    return [{'id': key, 'description': value} for key, value in BENCHMARK_QUERIES.items()]
