from ex07_default_mutable_object_bug_fix import add_tag, add_tag_fixed

def test_add_tag_bug():
    l1 = []
    l1 = add_tag("hello")
    l1 = add_tag("world")
    assert len(l1) == 2
    assert l1 == ["hello", "world"]

def test_corrected_add_tag():
    l1 = []
    l1 = add_tag_fixed("hello")
    l1 = add_tag_fixed("world")
    assert len(l1) == 1
    assert l1 == ["world"]