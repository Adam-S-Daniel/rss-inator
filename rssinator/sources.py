"""The feeds this repo builds, and the sites that already publish their own."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from functools import partial

from rssinator import extract
from rssinator.feed import Item


@dataclass(frozen=True)
class Source:
    slug: str
    title: str
    site_url: str
    extractor: Callable[[str, str], list[Item]]
    fetch_url: str = ""
    limit: int = 50
    # Fetch each item's page for its real title (for extractors that can only guess one).
    fetch_titles: int = 0
    description: str = field(default="")

    @property
    def url(self) -> str:
        return self.fetch_url or self.site_url


SOURCES: tuple[Source, ...] = (
    Source(
        slug="anthropic-news",
        title="Anthropic news",
        site_url="https://www.anthropic.com/news",
        extractor=partial(
            extract.dated_cards,
            # Model launches link to top-level pages such as /claude-opus-5-5;
            # long reads live under /features/ and /institute/.
            link_pattern=r"^https://www\.anthropic\.com/(news/[^/?]+|claude-[^/?]+|features/[^/?]+|institute/[^/?]+)$",
            # Category links ("Announcements", "Product") sit inside every card
            # and also match /news/; only the post's own link wraps its heading.
            heading_links_only=True,
        ),
    ),
    Source(
        slug="anthropic-research",
        title="Anthropic research",
        site_url="https://www.anthropic.com/research",
        extractor=partial(extract.dated_cards, link_pattern=r"^https://www\.anthropic\.com/research/[^/?]+$"),
    ),
    Source(
        slug="anthropic-engineering",
        title="Anthropic engineering",
        site_url="https://www.anthropic.com/engineering",
        # Engineering posts now live under /research/ but are listed here.
        extractor=partial(
            extract.dated_cards, link_pattern=r"^https://www\.anthropic\.com/(engineering|research)/[^/?]+$"
        ),
    ),
    Source(
        slug="claude-blog",
        title="Claude blog",
        site_url="https://claude.com/blog",
        fetch_url="https://claude.com/resources/articles",
        extractor=partial(
            extract.dated_cards, link_pattern=r"^https://claude\.com/(blog|resources/articles)/[^/?]+$"
        ),
    ),
    Source(
        slug="anthropic-frontier-red-team",
        title="Anthropic Frontier Red Team",
        site_url="https://www.anthropic.com/research/team/frontier-red-team",
        # Team pages list posts under /research/ that the main research page leaves out.
        extractor=partial(extract.dated_cards, link_pattern=r"^https://www\.anthropic\.com/research/[^/?]+$"),
    ),
    Source(
        slug="anthropic-interpretability",
        title="Anthropic interpretability research",
        site_url="https://www.anthropic.com/research/team/interpretability",
        # Team pages list posts under /research/ that the main research page leaves out.
        extractor=partial(extract.dated_cards, link_pattern=r"^https://www\.anthropic\.com/research/[^/?]+$"),
    ),
    Source(
        slug="anthropic-alignment-research",
        title="Anthropic alignment research",
        site_url="https://www.anthropic.com/research/team/alignment",
        # Team pages list posts under /research/ that the main research page leaves out.
        extractor=partial(extract.dated_cards, link_pattern=r"^https://www\.anthropic\.com/research/[^/?]+$"),
    ),
    Source(
        slug="anthropic-economics",
        title="Anthropic economic research",
        site_url="https://www.anthropic.com/research/team/economics",
        # Team pages list posts under /research/ that the main research page leaves out.
        extractor=partial(extract.dated_cards, link_pattern=r"^https://www\.anthropic\.com/research/[^/?]+$"),
    ),
    Source(
        slug="anthropic-societal-impacts",
        title="Anthropic societal impacts research",
        site_url="https://www.anthropic.com/research/team/societal-impacts",
        # Team pages list posts under /research/ that the main research page leaves out.
        extractor=partial(extract.dated_cards, link_pattern=r"^https://www\.anthropic\.com/research/[^/?]+$"),
    ),
    Source(
        slug="anthropic-science",
        title="Anthropic science",
        site_url="https://www.anthropic.com/science",
        # Team pages list posts under /research/ that the main research page leaves out.
        extractor=partial(extract.dated_cards, link_pattern=r"^https://www\.anthropic\.com/research/[^/?]+$"),
    ),
    Source(
        slug="anthropic-alignment",
        title="Anthropic Alignment Science blog",
        site_url="https://alignment.anthropic.com/",
        extractor=extract.month_toc,
    ),
    Source(
        slug="mustafa-suleyman",
        title="Mustafa Suleyman: writing",
        site_url="https://mustafa-suleyman.ai/",
        fetch_url="https://mustafa-suleyman.ai/sitemap.xml",
        extractor=extract.sitemap,
        limit=10,
        fetch_titles=10,
    ),
    Source(
        slug="dario-amodei",
        title="Dario Amodei: essays and posts",
        site_url="https://darioamodei.com/",
        fetch_url="https://darioamodei.com/sitemap.xml",
        # The sitemap's lastmod is the last edit, so an old essay may show a recent date.
        extractor=partial(extract.sitemap, link_pattern=r"^https://darioamodei\.com/(essay|post)/[^/?]+$"),
        limit=10,
        fetch_titles=10,
    ),
    Source(
        slug="luma-dc",
        title="Luma: Washington, DC events",
        site_url="https://luma.com/dc",
        extractor=extract.luma,
    ),
    Source(
        slug="luma-dc2",
        title="Luma: DC Data & AI Events",
        site_url="https://luma.com/DC2",
        extractor=extract.luma,
    ),
    Source(
        slug="ai-tinkerers-dc",
        title="AI Tinkerers DC",
        site_url="https://dc.aitinkerers.org/",
        extractor=partial(
            extract.dated_cards,
            link_pattern=r"^https://dc\.aitinkerers\.org/p/[^/?]+$",
            dates_are_events=True,
        ),
    ),
)

# Listed in the OPML so one import covers everything; these sites already publish a feed.
NATIVE_FEEDS: tuple[tuple[str, str, str], ...] = (
    # The Claude release notes moved from the help center to claude.com/changelog, which has its own feed.
    ("Claude release notes", "https://claude.com/changelog/rss.xml", "https://claude.com/changelog"),
    ("Transformer Circuits Thread", "https://transformer-circuits.pub/feed.xml", "https://transformer-circuits.pub/"),
    ("Chips and Cheese", "https://chipsandcheese.com/feed", "https://chipsandcheese.com"),
    # The site's plain /feed is empty: its essays and Field Notes are custom post
    # types ("article", "news"), which WordPress feeds only when asked for by name.
    (
        "The Humanist Review of AI",
        "https://humanistreview.ai/feed/?post_type%5B%5D=article&post_type%5B%5D=news",
        "https://humanistreview.ai/",
    ),
    # openai.com/news/ai-futures/ refuses automated requests (403), so this is
    # OpenAI's own all-news feed; it has no AI Futures category to filter on.
    ("OpenAI News", "https://openai.com/news/rss.xml", "https://openai.com/news/"),
)
