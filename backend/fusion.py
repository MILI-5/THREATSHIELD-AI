def fuse_results(rule_score, pattern_score, llm_score):

    # weighted system
    final_score = (
        rule_score * 0.4 +
        pattern_score * 0.3 +
        llm_score * 0.3
    )

    return min(int(final_score), 100)