"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Spell List': 'Spell List for Black Myth Wukong.',
    'Map Route': 'Map Route for Black Myth Wukong.',
    'Boss Checklist': 'Preset Boss Checklist on the Black Myth Wukong page.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# zj85-847b
