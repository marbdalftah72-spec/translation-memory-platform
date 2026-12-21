"""Translation Memory Platform."""
from .api import TranslationMemoryPlatform
from .models import Segment, GlossaryTerm, Match, QAIssue
from .config import Config
__version__="1.0.0"
__all__=["TranslationMemoryPlatform","Segment","GlossaryTerm","Match","QAIssue","Config","__version__"]
