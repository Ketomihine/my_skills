# Scvitools-Docs-Truly-Complete - Core Api Utils

**Pages:** 2

---

## scvi.utils.track — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.utils.track.html

**Contents:**
- scvi.utils.track
- Contents
- scvi.utils.track#

Progress bar with ‘rich’ and ‘tqdm’ styles.

sequence (Iterable) – Iterable sequence.

description (str (default: 'Working...')) – First text shown to left of progress bar.

disable (bool (default: False)) – Switch to turn off progress bar.

style (Literal['rich', 'tqdm'] (default: None)) – One of [“rich”, “tqdm”]. “rich” is interactive and is not persistent after close.

**kwargs – Keyword args to tqdm or rich.

scvi.train.LoudEarlyStopping

scvi.utils.setup_anndata_dsp

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
'Working...'
```

Example 2 (python):
```python
>>> from scvi.utils import track
>>> my_list = [1, 2, 3]
>>> for i in track(my_list):
...     print(i)
```

Example 3 (python):
```python
>>> from scvi.utils import track
>>> my_list = [1, 2, 3]
>>> for i in track(my_list):
...     print(i)
```

---

## scvi.utils.attrdict — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.utils.attrdict.html

**Contents:**
- scvi.utils.attrdict
- Contents
- scvi.utils.attrdict#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

A dictionary that allows for attribute-style access.

Dummy class that allows for backwards compatibility with the previous custom attrdict. Inherits from FrozenConfigDict.

Returns True if keys can contain ..

Returns True if it is converting dicts to ConfigDict automatically.

Returns True if object is locked.

Returns True if config dict is type safe.

copy_and_resolve_references([visit_map])

Returns a ConfigDict copy with FieldReferences replaced by values.

eq_as_configdict(other)

Type-invariant equals.

Returns value if key is present, or a user defined value otherwise.

Returns a one-way FieldReference.

Returns a FieldReference initialized on key's value.

Returns type of the field associated with a key.

Context manager which temporarily turns off type safety recursively.

items([preserve_field_references])

Returns list of dictionary key, value pairs, sorted by key.

iteritems([preserve_field_references])

Deterministically iterates over dictionary key, value pairs.

Deterministically iterates over dictionary keys, in sorted order.

itervalues([preserve_field_references])

Deterministically iterates over values in a config, sorted by their keys.

Returns the sorted list of all the keys defined in a config.

Locks object, preventing user from adding new fields.

to_dict([visit_map, preserve_field_references])

Converts ConfigDict to regular dict recursively with valid references.

to_json([json_encoder_cls])

Returns a JSON representation of the object, fails if there is a cycle.

to_json_best_effort(**kwargs)

Returns a best effort JSON representation of the object.

Returns a YAML representation of the object.

Grants user the ability to add new fields to ConfigDict.

Context manager which temporarily unlocks a ConfigDict.

update(*other, **kwargs)

Update values based on matching keys in another dict-like object.

update_from_flattened_dict(flattened_dict[, ...])

In-place updates values taken from a flattened dict.

values([preserve_field_references])

Returns the list of all values in a config, sorted by their keys.

Returns True if keys can contain ..

Returns True if it is converting dicts to ConfigDict automatically.

Returns True if object is locked.

Returns True if config dict is type safe.

Returns a ConfigDict copy with FieldReferences replaced by values.

If the object is a FrozenConfigDict, the copy returned is also a FrozenConfigDict. However, note that FrozenConfigDict should already have FieldReferences resolved to values, so this method effectively produces a deep copy.

Note: As with __eq__() and __init__(), this may not behave as expected on a ConfigDict with self-references contained in lists, tuples, or custom types.

visit_map (default: None) – A mapping from ConfigDict object ids to their copy. Method is recursive in nature, and it will call “.copy_and_resolve_references(visit_map)” on each encountered object, unless it is already in visit_map.

ConfigDict copy with previous FieldReferences replaced by values.

Type-invariant equals.

This is like __eq__, except it does not distinguish FrozenConfigDict from ConfigDict. For example:

other – Object to compare self to.

True if self == other after conversion to ConfigDict.

Returns value if key is present, or a user defined value otherwise.

Returns a one-way FieldReference.

key – Key for field we want to reference.

Returns a FieldReference initialized on key’s value.

Returns type of the field associated with a key.

Context manager which temporarily turns off type safety recursively.

Returns list of dictionary key, value pairs, sorted by key.

preserve_field_references (default: False) – (bool) Whether to preserve FieldReferences if the ConfigDict has them. By default, False: any FieldReferences will be resolved in the result.

The key, value pairs in the config, sorted by key.

Deterministically iterates over dictionary key, value pairs.

preserve_field_references (default: False) – (bool) Whether to preserve FieldReferences if the ConfigDict has them. By default, False: any FieldReferences will be resolved in the result.

The key, value pairs in the config, sorted by key.

Deterministically iterates over dictionary keys, in sorted order.

Deterministically iterates over values in a config, sorted by their keys.

preserve_field_references (default: False) – (bool) Whether to preserve FieldReferences if the ConfigDict has them. By default, False: any FieldReferences will be resolved in the result.

The values in the config, sorted by their corresponding keys.

Returns the sorted list of all the keys defined in a config.

Locks object, preventing user from adding new fields.

Converts ConfigDict to regular dict recursively with valid references.

By default, the output dict will not contain FieldReferences, any present in the ConfigDict will be resolved. However, if preserve_field_references is True, the output dict will contain FieldReferences where the original ConfigDict has them. They will not be the same as the ConfigDict’s, and their ops will be applied and dropped.

Note: As with __eq__() and __init__(), this may not behave as expected on a ConfigDict with self-references contained in lists, tuples, or custom types.

visit_map (default: None) – A mapping from object ids to their dict representation. Method is recursive in nature, and it will call “.to_dict(visit_map)” on each encountered object, unless it is already in visit_map.

preserve_field_references (default: False) – (bool) Whether the output dict should have FieldReferences if the ConfigDict has them. By default, False: any FieldReferences will be resolved and the result will go to the dict.

Dictionary with the same values and references structure as a callingConfigDict.

Returns a JSON representation of the object, fails if there is a cycle.

json_encoder_cls (default: None) – An optional JSON encoder class to customize JSON serialization.

**kwargs – Keyword arguments for json.dumps. They cannot contain “cls” as this method specifies it on its own.

JSON representation of the object.

TypeError – If self contains set, frozenset, custom type fields or any other objects that are not JSON serializable.

Returns a best effort JSON representation of the object.

Tries to serialize objects not inherently supported by JSON encoder. This may result in the configdict being partially serialized, skipping the unserializable bits. Ensures that no errors are thrown. Fails if there is a cycle.

**kwargs – Keyword arguments for json.dumps. They cannot contain “cls” as this method specifies it on its own.

JSON representation of the object.

Returns a YAML representation of the object.

ConfigDict serializes types of fields as well as the values of fields themselves. Deserializing the YAML representation hence requires using YAML’s UnsafeLoader:

` yaml.load(cfg.to_yaml(), Loader=yaml.UnsafeLoader) `

` yaml.unsafe_load(cfg.to_yaml()) `

Please see the PyYAML documentation and https://msg.pyyaml.org/load for more details on the consequences of this.

**kwargs – Keyword arguments for yaml.dump.

YAML representation of the object.

Grants user the ability to add new fields to ConfigDict.

In most cases, the unlocked() context manager should be preferred to the direct use of the unlock method.

Context manager which temporarily unlocks a ConfigDict.

Update values based on matching keys in another dict-like object.

Mimics the built-in dict’s update method: iterates over a given mapping object and adds/overwrites keys with the given mapping’s values for those keys.

Differs from dict.update in that it operates recursively on existing keys that are already a ConfigDict (i.e. calls their update() on the corresponding value from other), and respects the ConfigDict’s type safety status.

If keyword arguments are specified, the ConfigDict is updated with those key/value pairs.

*other – A (single) dict-like container, e.g. a dict or ConfigDict.

**kwargs – Additional keyword arguments to update the ConfigDict.

TypeError – if more than one value for other is specified.

In-place updates values taken from a flattened dict.

This allows a potentially nested source ConfigDict of the following form:

to be updated from a dict containing paths navigating to child items, of the following form:

Note that update_from_flattened_dict will allow you add (not just update) leaf nodes - for example, ‘b.c.e’ above

This filters paths_dict to only contain paths starting with strip_prefix and strips the prefix when applying the update.

For example, consider we have the following values returned as flags:

Then we will now have:

flattened_dict – A mapping (key path) -> value.

strip_prefix (default: '') – A prefix to be stripped from path. If specified, only paths matching strip_prefix will be processed.

KeyError – if any of the key paths can’t be found.

Returns the list of all values in a config, sorted by their keys.

preserve_field_references (default: False) – (bool) Whether to preserve FieldReferences if the ConfigDict has them. By default, False: any FieldReferences will be resolved in the result.

The values in the config, sorted by their corresponding keys.

scvi.utils.setup_anndata_dsp

scvi.external.decipher.utils.Trajectory

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
attrdict.allow_dotted_keys
```

Example 2 (unknown):
```unknown
attrdict.convert_dict
```

Example 3 (unknown):
```unknown
attrdict.is_locked
```

Example 4 (unknown):
```unknown
attrdict.is_type_safe
```

Example 5 (unknown):
```unknown
attrdict.as_configdict()
```

Example 6 (unknown):
```unknown
attrdict.copy_and_resolve_references()
```

Example 7 (unknown):
```unknown
attrdict.eq_as_configdict()
```

Example 8 (unknown):
```unknown
attrdict.get()
```

Example 9 (unknown):
```unknown
attrdict.get_oneway_ref()
```

Example 10 (unknown):
```unknown
attrdict.get_ref()
```

Example 11 (unknown):
```unknown
attrdict.get_type()
```

Example 12 (unknown):
```unknown
attrdict.ignore_type()
```

Example 13 (unknown):
```unknown
attrdict.items()
```

Example 14 (unknown):
```unknown
attrdict.iteritems()
```

Example 15 (unknown):
```unknown
attrdict.iterkeys()
```

Example 16 (unknown):
```unknown
attrdict.itervalues()
```

Example 17 (unknown):
```unknown
attrdict.keys()
```

Example 18 (unknown):
```unknown
attrdict.lock()
```

Example 19 (unknown):
```unknown
attrdict.to_dict()
```

Example 20 (unknown):
```unknown
attrdict.to_json()
```

Example 21 (unknown):
```unknown
attrdict.to_json_best_effort()
```

Example 22 (unknown):
```unknown
attrdict.to_yaml()
```

Example 23 (unknown):
```unknown
attrdict.unlock()
```

Example 24 (unknown):
```unknown
attrdict.unlocked()
```

Example 25 (unknown):
```unknown
attrdict.update()
```

Example 26 (unknown):
```unknown
attrdict.update_from_flattened_dict()
```

Example 27 (python):
```python
attrdict.values()
```

Example 28 (unknown):
```unknown
FrozenConfigDict
```

Example 29 (unknown):
```unknown
allow_dotted_keys
```

Example 30 (unknown):
```unknown
convert_dict
```

Example 31 (unknown):
```unknown
is_type_safe
```

Example 32 (unknown):
```unknown
as_configdict
```

Example 33 (unknown):
```unknown
copy_and_resolve_references
```

Example 34 (unknown):
```unknown
eq_as_configdict
```

Example 35 (unknown):
```unknown
get_oneway_ref
```

Example 36 (unknown):
```unknown
ignore_type
```

Example 37 (unknown):
```unknown
to_json_best_effort
```

Example 38 (unknown):
```unknown
update_from_flattened_dict
```

Example 39 (unknown):
```unknown
cd = ConfigDict()
fcd = FrozenConfigDict()
fcd.eq_as_configdict(cd)  # Returns True
```

Example 40 (unknown):
```unknown
cd = ConfigDict()
fcd = FrozenConfigDict()
fcd.eq_as_configdict(cd)  # Returns True
```

Example 41 (python):
```python
cfg = config_dict.ConfigDict(dict(a=1))
cfg.b = cfg.get_oneway_ref('a')

cfg.a = 2
print(cfg.b)  # 2

cfg.b = 3
print(cfg.a)  # 2 (would have been 3 if using get_ref())
print(cfg.b)  # 3
```

Example 42 (python):
```python
cfg = config_dict.ConfigDict(dict(a=1))
cfg.b = cfg.get_oneway_ref('a')

cfg.a = 2
print(cfg.b)  # 2

cfg.b = 3
print(cfg.a)  # 2 (would have been 3 if using get_ref())
print(cfg.b)  # 3
```

Example 43 (unknown):
```unknown
`
yaml.load(cfg.to_yaml(), Loader=yaml.UnsafeLoader)
`
```

Example 44 (unknown):
```unknown
`
yaml.unsafe_load(cfg.to_yaml())
`
```

Example 45 (unknown):
```unknown
cfg = ConfigDict({
    'a': 1,
    'b': {
        'c': {
            'd': 2
        }
    }
})
```

Example 46 (unknown):
```unknown
cfg = ConfigDict({
    'a': 1,
    'b': {
        'c': {
            'd': 2
        }
    }
})
```

Example 47 (unknown):
```unknown
updates = {
    'a': 2,
    'b.c.d': 3,
    'b.c.e': 4,
}
```

Example 48 (unknown):
```unknown
updates = {
    'a': 2,
    'b.c.d': 3,
    'b.c.e': 4,
}
```

Example 49 (unknown):
```unknown
flags = {
    'flag1': x,
    'flag2': y,
    'config': 'some_file.py',
    'config.a.b': 1,
    'config.a.c': 2
}

config = ConfigDict({
    'a': {
        'b': 0,
        'c': 0
    }
})

config.update_from_flattened_dict(flags, 'config.')
```

Example 50 (unknown):
```unknown
flags = {
    'flag1': x,
    'flag2': y,
    'config': 'some_file.py',
    'config.a.b': 1,
    'config.a.c': 2
}

config = ConfigDict({
    'a': {
        'b': 0,
        'c': 0
    }
})

config.update_from_flattened_dict(flags, 'config.')
```

Example 51 (unknown):
```unknown
config = ConfigDict({
    'a': {
        'b': 1,
        'c': 2
    }
})
```

Example 52 (unknown):
```unknown
config = ConfigDict({
    'a': {
        'b': 1,
        'c': 2
    }
})
```

Example 53 (unknown):
```unknown
attrdict.allow_dotted_keys
```

Example 54 (unknown):
```unknown
attrdict.convert_dict
```

Example 55 (unknown):
```unknown
attrdict.is_locked
```

Example 56 (unknown):
```unknown
attrdict.is_type_safe
```

Example 57 (unknown):
```unknown
attrdict.as_configdict()
```

Example 58 (unknown):
```unknown
attrdict.copy_and_resolve_references()
```

Example 59 (unknown):
```unknown
attrdict.eq_as_configdict()
```

Example 60 (unknown):
```unknown
attrdict.get()
```

Example 61 (unknown):
```unknown
attrdict.get_oneway_ref()
```

Example 62 (unknown):
```unknown
attrdict.get_ref()
```

Example 63 (unknown):
```unknown
attrdict.get_type()
```

Example 64 (unknown):
```unknown
attrdict.ignore_type()
```

Example 65 (unknown):
```unknown
attrdict.items()
```

Example 66 (unknown):
```unknown
attrdict.iteritems()
```

Example 67 (unknown):
```unknown
attrdict.iterkeys()
```

Example 68 (unknown):
```unknown
attrdict.itervalues()
```

Example 69 (unknown):
```unknown
attrdict.keys()
```

Example 70 (unknown):
```unknown
attrdict.lock()
```

Example 71 (unknown):
```unknown
attrdict.to_dict()
```

Example 72 (unknown):
```unknown
attrdict.to_json()
```

Example 73 (unknown):
```unknown
attrdict.to_json_best_effort()
```

Example 74 (unknown):
```unknown
attrdict.to_yaml()
```

Example 75 (unknown):
```unknown
attrdict.unlock()
```

Example 76 (unknown):
```unknown
attrdict.unlocked()
```

Example 77 (unknown):
```unknown
attrdict.update()
```

Example 78 (unknown):
```unknown
attrdict.update_from_flattened_dict()
```

Example 79 (python):
```python
attrdict.values()
```

---
