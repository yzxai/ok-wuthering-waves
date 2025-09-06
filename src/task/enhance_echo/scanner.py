import time
from ok import Logger

logger = Logger.get_logger(__name__)


class EchoScanner:
    """
    This class is responsible for scanning all echoes in the backpack.
    It iterates through the echo list and captures a screenshot of each
    echo's details panel.
    """

    def __init__(self, task):
        self.task = task

    def scan(self, max_scrolls: int = 100) -> list:
        """
        Scans all echoes and returns a list of screenshots.

        Args:
            max_scrolls: A safeguard to prevent infinite loops.

        Returns:
            A list of numpy arrays, where each array is a screenshot
            of an echo's details panel.
        """
        logger.info("Starting echo scan...")
        screenshots = []
        last_screenshot_hash = None
        scroll_count = 0

        while scroll_count < max_scrolls:
            # 1. Capture the current view of the echo panel
            # The coordinates need to be determined by analyzing the game UI.
            # e.g., screenshot = self.task.screenshot(region=(x, y, w, h))
            screenshot = self.task.screenshot() # Placeholder for whole screen
            
            # 2. Check for duplicates to detect the end of the list
            current_hash = hash(screenshot.tobytes())
            if current_hash == last_screenshot_hash:
                logger.info("Reached the end of the echo list.")
                break
            
            screenshots.append(screenshot)
            last_screenshot_hash = current_hash

            # 3. Move to the next echo
            # This will be handled by the controller.
            # For now, we just log it.
            logger.info(f"Scanned echo #{len(screenshots)}. Scrolling to next...")
            self.task.scroll(1) # Placeholder for scrolling down
            
            time.sleep(0.5) # Wait for the UI to update
            scroll_count += 1

        if scroll_count >= max_scrolls:
            logger.warning("Scan stopped after reaching max scrolls. The list might be incomplete.")

        logger.info(f"Scan complete. Found {len(screenshots)} echoes.")
        return screenshots
