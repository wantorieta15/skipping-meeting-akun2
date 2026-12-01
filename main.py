#!/usr/bin/env python3
"""Reviser rewrite for 'The Funniest Excuse for Skipping a Meeting'.

Writes the one-line excuse to entry.txt. Pure stdlib, no network,
no secrets, no dependencies.

Structure (reviser): the excuse is assembled from ordered fragments by
``ExcuseText``, the destination is resolved by ``OutputTarget``, and
``EntryPublisher`` ties the two together. ``main()`` only wires the
objects and returns a process exit code.
"""

import os
import sys

OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_FILE_MODE = 0o644

# Fragments of the entry text, in order. The em dash is written as an
# escape so the source stays plain ASCII. Joined, they reproduce the
# entry exactly: "My Wi-Fi died the exact second it was my turn to
# present — three meetings in a row, like it was dodging the meeting
# for me."
_FRAGMENTS = (
    "My Wi-Fi died the exact second it was my turn to present ",
    "\u2014",
    " three meetings in a row, like it was dodging the meeting for me.",
)


class ExcuseText:
    """Holds the entry text, assembled from its fragments."""

    def __init__(self, fragments=_FRAGMENTS):
        self._fragments = tuple(fragments)

    def build(self):
        pieces = []
        for piece in self._fragments:
            pieces.append(piece)
        return "".join(pieces)

    def validate(self, content):
        if "\u2014" not in content:
            raise ValueError("entry text is missing its em dash")
        if not content.endswith("."):
            raise ValueError("entry text must end with a full stop")
        if content != content.strip():
            raise ValueError("entry text must not have leading/trailing space")
        return content


class OutputTarget:
    """Resolves where entry.txt goes and prepares that directory."""

    def __init__(self, env=None, filename=OUTPUT_FILENAME):
        self._env = os.environ if env is None else env
        self._filename = filename

    def directory(self):
        raw = self._env.get(OUTPUT_ENV_VAR)
        if raw is not None:
            raw = raw.strip()
        if not raw:
            return DEFAULT_OUTPUT_DIR
        return raw

    def path(self):
        folder = self.directory()
        os.makedirs(folder, exist_ok=True)
        return os.path.join(folder, self._filename)


class EntryPublisher:
    """Writes an excuse text to the resolved output path."""

    def __init__(self, text, target):
        self._text = text
        self._target = target

    def publish(self):
        content = self._text.validate(self._text.build())
        destination = self._target.path()
        handle = open(destination, "w", encoding="utf-8")
        try:
            handle.write(content)
        finally:
            handle.close()
        os.chmod(destination, OUTPUT_FILE_MODE)
        return destination


def build_publisher(env=None):
    text = ExcuseText()
    target = OutputTarget(env=env)
    return EntryPublisher(text, target)


def main(argv=None):
    publisher = build_publisher()
    destination = publisher.publish()
    sys.stdout.write(destination + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
