import re
from dataclasses import dataclass
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d12ex.txt"

input = input_file.read_text(encoding="utf-8")


@dataclass(frozen=True)
class Room:
    name: str
    tiles: tuple[str, ...]  # H rader à W tecken
    walls: tuple[str, ...]  # H rader à W tecken ('#' = vägg, '.' = passage)

    @property
    def height(self) -> int:
        return len(self.tiles)

    @property
    def width(self) -> int:
        return len(self.tiles[0]) if self.tiles else 0


def parse_rooms(text: str) -> dict[str, Room]:
    rooms: dict[str, Room] = {}
    current_name: str | None = None
    rows: list[str] = []
    expected_width: int | None = None

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        match = re.fullmatch(r'Room\s+"([^"]+)"\s*:?', line)
        if match:
            if current_name is not None:
                rooms[current_name] = _build_room(current_name, rows)
            current_name = match.group(1)
            rows = []
            continue

        if expected_width is None:
            expected_width = len(line)

        if len(line) != expected_width:
            raise ValueError(
                f"Radlängd {len(line)} matchar inte förväntad bredd {expected_width} i {current_name!r}: {line!r}"
            )
        rows.append(line)

    if current_name is not None:
        rooms[current_name] = _build_room(current_name, rows)

    return rooms


def _build_room(name: str, rows: list[str]) -> Room:
    if len(rows) % 2 != 0 or not rows:
        raise ValueError(
            f'Room "{name}" förväntade ett jämnt antal rader (tiles + walls), fick {len(rows)}'
        )
    half = len(rows) // 2
    return Room(
        name=name,
        tiles=tuple(rows[:half]),
        walls=tuple(rows[half:]),
    )


x = parse_rooms(input)
print(x)
