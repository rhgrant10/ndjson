#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Tests for `ndjson` package."""
import json
import sys

import pytest
import six

import ndjson


@pytest.fixture
def data():
    return [
        {'bar': 'spam', 'baz': ['eggs', 'spam'], 'foo': 'spam'},
        {'bar': 'ham', 'baz': ['eggs', 'ham'], 'foo': 'ham'},
    ]


def test_reader(data):
    text = '\n'.join(json.dumps(item) for item in data) + '\n'

    fp = six.StringIO(text)
    reader = ndjson.reader(fp)

    read_items = [item for item in reader]

    assert read_items == data


@pytest.mark.parametrize('stream', [six.StringIO, six.BytesIO])
def test_reader_skips_blank_lines(stream):
    text = u'\n \t\r\n{"id": 1}\n\n{"id": 2}\n \n'
    if stream is six.BytesIO:
        if (3, 0) <= sys.version_info < (3, 6):
            pytest.skip('json.loads does not accept bytes on Python 3.0-3.5')
        text = text.encode('utf-8')
    assert list(ndjson.reader(stream(text))) == [{'id': 1}, {'id': 2}]
