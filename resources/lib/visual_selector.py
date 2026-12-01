"""Portable Kodi picker rows with optional local thumbnails."""

from dataclasses import dataclass

from .appearance_layers import NEUTRAL
from .styles import local_image

@dataclass(frozen=True)
class BackdropSample:
    base: str = ''
    underlay: str = ''
    photo: str = ''
    shade: str = ''


@dataclass(frozen=True)
class TileSample:
    footprint: str
    role: str
    title: str
    section: str = ''
    detail: str = ''
    base: str = ''
    photo: str = ''
    foreground: str = ''
    shade: str = ''
    accent: str = ''
    ink: str = 'tick'
    photo_fit: bool = False
    foreground_fit: bool = True
    shelf: bool = False
    photo_diffuse: str = NEUTRAL
    foreground_diffuse: str = NEUTRAL


@dataclass(frozen=True)
class Preview:
    # Construct with an image directly only for a validated package/VFS path.
    image: str = ''
    color: str = ''  # optional Kodi AARRGGBB swatch when no image is supplied
    cells: tuple[str, ...] = ()
    sample: TileSample | BackdropSample | None = None
    scale: int = 0  # relative size swatch, in one of the fixed percentage steps

    @classmethod
    def local(cls, *images):
        return cls(next((path for image in images if (path := local_image(image))), ''))


@dataclass(frozen=True)
class Row:
    title: str
    detail: str = ''
    preview: Preview = Preview()
    current: bool = False

    @property
    def caption(self):
        return ' · '.join(filter(None, (self.title, self.detail)))


def select(dialog, title, rows, *, list_item, preselect=-1):
    """Choose through Kodi's own modal and return the original row index."""
    if not rows:
        return None
    entries = []
    for row in rows:
        detail = ' · '.join(filter(None, ('Current' if row.current else '', row.detail)))
        item = list_item(row.title, detail, offscreen=True)
        sample = row.preview.sample
        thumbnail = row.preview.image or (local_image(sample.photo) if sample else '')
        if thumbnail:
            item.setArt({'thumb': thumbnail, 'icon': thumbnail})
        entries.append(item)
    selected = preselect if type(preselect) is int and 0 <= preselect < len(entries) else -1
    index = dialog.select(title, entries, preselect=selected, useDetails=True)
    return index if type(index) is int and 0 <= index < len(entries) else None


def select_options(dialog, title, labels, previews, selected, *, list_item):
    """Choose a descriptor by position. Callers provide only trusted local images."""
    rows = [Row(label, value.get('detail', ''),
                 Preview(value.get('image', ''), value.get('color', ''), value.get('cells', ()), value.get('sample'),
                         value.get('scale', 0)),
                value.get('current', False))
            for label, value in zip(labels, previews, strict=True)]
    return select(dialog, title, rows, list_item=list_item, preselect=selected)
