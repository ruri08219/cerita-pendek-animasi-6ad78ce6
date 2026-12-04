#!/usr/bin/env python3
"""Entry program for the make.fun "Cerita Pendek Terbaik untuk Animasi AI" bounty.

Writes one short story ("Ojek ke Tahun 1998", 714 characters) to
/output/entry.txt, using only the Python standard library.

The story: Rudi drives an ojek that takes fares to years, not addresses.
One night a young man rides back to Gang Melati, 1998, to watch himself
at ten waiting for his father to come home — and the driver recognises
the scar and the untied shoelaces, because he is the father.

After writing, the program reads the file back and verifies the content,
the character count and the 0644 mode, so a silent short write can never
pass as a valid entry.
"""

import hashlib
import os
import stat
import tempfile

STORY = (
    "Rudi mengojek bukan ke alamat, tapi ke tahun. "
    "Argometernya menunjukkan 1998, 2011, 2003 \u2014 penumpang memilih, "
    "ia mengantar. Suatu malam seorang pemuda naik dan berkata, "
    "'Gang Melati, 1998. Sebelum hujan.' Rudi mengangguk dan menarik gas. "
    "Argometer berdetak mundur: 2026, 2015, 2004, 1998. "
    "Jalanan berubah di belakang mereka: aspal jadi tanah, "
    "lampu neon jadi lampu minyak, "
    "dan hujan yang belum turun menggantung di udara. "
    "Di ujung gang, pemuda itu menunjuk jendela kecil. "
    "'Itu aku,' bisiknya. 'Umur sepuluh. Lagi nunggu Bapak pulang.' "
    "Rudi menatap bekas luka di dagu pemuda itu, "
    "sepatu yang talinya selalu lepas \u2014 persis seperti anak di jendela. "
    "'Bapakmu pulang, kok,' katanya pelan. "
    "'Dan iya, kita baik-baik saja.'"
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(text):
    """Write text to OUTPUT_PATH with mode 0644 via a temp file + rename."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        # A 0600 entry.txt is rejected as unreadable by the grader, so the
        # mode must be set BEFORE the rename makes it visible.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def verify_entry(text):
    """Read the entry back: content, length and mode must all match."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt content differs from the story"
    assert 1 <= len(written) <= 1000, "entry length %d out of gate range" % len(written)
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, "entry.txt mode %o, expected 0644" % mode
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print("verified %s (%d chars, mode 0644, sha256 %s)" % (OUTPUT_PATH, len(written), digest))


def main():
    write_entry(STORY)
    verify_entry(STORY)


if __name__ == "__main__":
    main()
