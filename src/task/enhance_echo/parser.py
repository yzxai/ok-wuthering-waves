import re
from ok import Logger

logger = Logger.get_logger(__name__)


class EchoParser:
    """
    This class is responsible for parsing a screenshot of an echo's
    details panel and extracting structured data from it.
    """

    def __init__(self, task):
        self.task = task
        # Pre-compile regex for performance
        self.stat_regex = re.compile(r"([^\+]+)\+([\d\.]+%)?")

    def parse(self, screenshot) -> dict | None:
        """
        Parses a single screenshot to extract echo data.

        Args:
            screenshot: A numpy array representing the screenshot.

        Returns:
            A dictionary containing the echo's data, or None if
            parsing fails.
        """
        logger.info("Parsing new echo screenshot...")

        try:
            # The following steps are placeholders.
            # They require precise coordinates and feature templates
            # which must be determined by analyzing the game's UI.

            # 1. Identify main stat
            main_stat_region = self._find_main_stat_region(screenshot)
            main_stat_text = self.task.ocr(main_stat_region)
            main_stat = self._parse_stat_text(main_stat_text)

            # 2. Identify sub stats
            sub_stats = []
            for i in range(5): # Max 5 sub stats
                sub_stat_region = self._find_sub_stat_region(screenshot, i)
                if sub_stat_region is None: # No more stats
                    break
                sub_stat_text = self.task.ocr(sub_stat_region)
                sub_stat = self._parse_stat_text(sub_stat_text)
                if sub_stat:
                    sub_stats.append(sub_stat)

            # 3. Identify other info (COST, level, etc.)
            cost = self._find_cost(screenshot)
            level = self._find_level(screenshot)

            echo_data = {
                "cost": cost,
                "level": level,
                "main_stat": main_stat,
                "sub_stats": sub_stats,
            }
            logger.info(f"Successfully parsed echo data: {echo_data}")
            return echo_data

        except Exception as e:
            logger.error(f"Failed to parse echo screenshot: {e}")
            # Optionally save the failed screenshot for debugging
            # self.task.save_screenshot(screenshot, "parser_failed")
            return None

    def _parse_stat_text(self, text: str) -> dict | None:
        """Helper function to parse a stat string like '攻击力+4.3%'."""
        match = self.stat_regex.match(text.strip())
        if match:
            return {"name": match.group(1).strip(), "value": match.group(2) or ""}
        return None

    # Placeholder methods for finding UI regions
    # These will use self.task.find_feature() with pre-defined templates.

    def _find_main_stat_region(self, screenshot):
        # return self.task.find_feature('main_stat_template', screenshot).region
        return screenshot # Placeholder

    def _find_sub_stat_region(self, screenshot, index):
        # return self.task.find_feature(f'sub_stat_{index}_template', screenshot).region
        return None # Placeholder

    def _find_cost(self, screenshot):
        # ocr_result = self.task.ocr(cost_region) ...
        return 4 # Placeholder

    def _find_level(self, screenshot):
        # ocr_result = self.task.ocr(level_region) ...
        return 0 # Placeholder
