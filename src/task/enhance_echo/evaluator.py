from ok import Logger

logger = Logger.get_logger(__name__)


class EchoEvaluator:
    """
    This class is responsible for evaluating a parsed echo based on
    user-defined rules (presets) and deciding the course of action.
    """

    def __init__(self, task):
        self.task = task

    def evaluate(self, echo_data: dict, preset: dict) -> str:
        """
        Evaluates a single echo based on the active preset.

        Args:
            echo_data: A dictionary of parsed echo data from EchoParser.
            preset: A dictionary containing the rules for the active preset.

        Returns:
            A decision string: "UPGRADE", "LOCK", "RECYCLE", or "SKIP".
        """
        if not echo_data or not preset:
            logger.warning("Invalid data or preset for evaluation.")
            return "SKIP"

        score = self._calculate_score(echo_data, preset)
        logger.info(f"Calculated score for echo: {score}")

        # Decision logic based on score thresholds
        if score >= preset.get('score_threshold_upgrade', 999):
            logger.info(f"Score {score} is above upgrade threshold. Decision: UPGRADE")
            return "UPGRADE"
        elif score >= preset.get('score_threshold_lock', 999):
            logger.info(f"Score {score} is above lock threshold. Decision: LOCK")
            return "LOCK"
        else:
            logger.info(f"Score {score} is below thresholds. Decision: SKIP")
            return "SKIP"

    def _calculate_score(self, echo_data: dict, preset: dict) -> int:
        """
        Calculates a score for the echo based on the preset's weights.
        """
        score = 0
        main_stats_priority = preset.get('main_stats_priority', {})
        sub_stats_weight = preset.get('sub_stats_weight', {})

        # 1. Evaluate main stat
        main_stat_name = echo_data.get('main_stat', {}).get('name')
        if main_stat_name in main_stats_priority:
            score += main_stats_priority[main_stat_name]
        else:
            # If main stat doesn't match, it's worthless for this preset.
            return 0

        # 2. Evaluate sub stats
        for sub_stat in echo_data.get('sub_stats', []):
            sub_stat_name = sub_stat.get('name')
            if sub_stat_name in sub_stats_weight:
                score += sub_stats_weight[sub_stat_name]

        return score
