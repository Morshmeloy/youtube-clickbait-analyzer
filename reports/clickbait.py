from typing import List, Dict, Any
from .base import Report


class ClickbaitReport(Report):
    """Отчёт для поиска кликбейтных видео."""

    report_name = 'clickbait'  
    CTR_THRESHOLD = 15
    RETENTION_THRESHOLD = 40

    def _is_clickbait(self, video: Dict[str, Any]) -> bool:
        return (video['ctr'] > self.CTR_THRESHOLD and
                video['retention_rate'] < self.RETENTION_THRESHOLD)

    def generate(self, videos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        clickbait_videos = [v for v in videos if self._is_clickbait(v)]
        clickbait_videos.sort(key=lambda v: v['ctr'], reverse=True)
        return clickbait_videos