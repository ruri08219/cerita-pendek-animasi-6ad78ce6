#!/usr/bin/env python3
"""Entry program for the make.fun "Cerita Pendek Terbaik untuk Animasi AI" bounty.

Writes one short story ("Ojek ke Tahun 1998", 714 characters) to
/output/entry.txt, using only the Python standard library.
"""

import os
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


def main():
    text = STORY
    assert 1 <= len(text) <= 1000, "story length %d out of gate range" % len(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(text)))


if __name__ == "__main__":
    main()
