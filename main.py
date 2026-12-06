"""Write one deterministic late-for-work excuse as UTF-8 text."""

import os


TEXT = (
    "Sorry I'm late. My dog limped, then switched legs halfway to the car. "
    "We had to have a talk."
)


def main():
    assert 1 <= len(TEXT) <= 120
    assert TEXT.strip()
    assert '\n' not in TEXT and '\r' not in TEXT
    assert not any(token in TEXT.lower() for token in ('http', 'www.', '@', '#'))

    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as output:
        output.write(TEXT)


if __name__ == '__main__':
    main()
