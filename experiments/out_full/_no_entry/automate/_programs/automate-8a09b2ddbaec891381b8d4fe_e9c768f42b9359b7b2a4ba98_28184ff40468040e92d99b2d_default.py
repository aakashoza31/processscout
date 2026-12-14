import sand3d as s3d


def sliding_crate():
    fixed_base = fixed_base_body()
    sliding_carriage = carriage(fixed_base, "sliding_carriage", x=-4.55, y=-0.47, z=4.15, ry=-90)
    return s3d.assembly("sliding_crate", fixed_base, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(0, 33))
    return sliding_carriage


def fixed_base_body():
    fixed_crate_half_piece = fixed_crate_half("fixed_base_piece")
    fixed_crate_half_piece = s3d.transform(fixed_crate_half_piece, x=-18.12, y=0.03, z=38.35)
    return s3d.group("fixed_base", fixed_crate_half_piece)


def sliding_carriage_body(name):
    sliding_crate_half_piece = sliding_crate_half(f"{name}_piece")
    sliding_crate_half_piece = s3d.transform(sliding_crate_half_piece, x=34.19, y=0.5, z=-21, ry=90)
    return s3d.group(name, sliding_crate_half_piece)


def sliding_crate_half(name, w=42, d=73, h=72, wall=4, lip=2, tongue=4.5, floor_step=0.82, pin_d=2.9):
    xback = w / 2 - 0.5
    xfront = xback - w
    root = s3d.at(
        s3d.extrude(name, s3d.rect(w - tongue, d), wall, both=True),
        x=(xback + xfront + tongue) / 2,
        z=-h / 2 + wall / 2,
    )
    tab = s3d.at(
        s3d.extrude("sliding tongue", s3d.rect(tongue, d - 2 * wall), wall - 2 * floor_step, both=True),
        x=xfront + tongue / 2,
        z=-h / 2 + wall / 2,
    )
    root = s3d.join(root, tab)
    post = s3d.at(
        s3d.extrude("post", s3d.rect(wall + lip / 2, wall), h, both=True),
        x=xback - (wall + lip / 2) / 2,
        y=d / 2 - wall / 2,
    )
    rebate = s3d.at(
        s3d.extrude("post lip", s3d.rect(wall, lip), h, both=True),
        x=xback - wall / 2,
        y=d / 2 - wall - lip / 2,
    )
    post = s3d.join(post, rebate)
    root = s3d.join(root, post, s3d.transform(s3d.copy(post), mirror="y"))
    header = s3d.at(
        s3d.extrude("header", s3d.rect(wall, d), wall + lip, both=True),
        x=xback - wall / 2,
        z=h / 2 - (wall + lip) / 2,
    )
    header_lip = s3d.at(
        s3d.extrude("header lip", s3d.rect(lip / 2, d), wall, both=True),
        x=xback - wall - lip / 4,
        z=h / 2 - wall / 2,
    )
    sill = s3d.at(
        s3d.extrude("back sill", s3d.rect(wall, d), lip, both=True),
        x=xback - wall / 2,
        z=-h / 2 + wall + lip / 2,
    )
    root = s3d.join(root, header, header_lip, sill)
    arm_length = w - wall - tongue
    arm = s3d.at(
        s3d.extrude("top rail", s3d.rect(arm_length, wall), wall + lip, both=True),
        x=xfront + tongue + arm_length / 2,
        y=d / 2 - wall / 2,
        z=h / 2 - (wall + lip) / 2,
    )
    arm_lip = s3d.at(
        s3d.extrude("rail lip", s3d.rect(arm_length, lip), wall, both=True),
        x=xfront + tongue + arm_length / 2,
        y=d / 2 - wall - lip / 2,
        z=h / 2 - wall / 2,
    )
    pin = s3d.at(
        s3d.extrude("hinge pin", s3d.circle(pin_d), tongue, both=True),
        ry=90,
        x=xfront + tongue / 2,
        y=d / 2 - (wall + lip) / 2,
        z=h / 2 - (wall + lip) / 2 + 0.5,
    )
    arm = s3d.join(arm, arm_lip, pin)
    root = s3d.join(root, arm, s3d.transform(s3d.copy(arm), mirror="y"))
    runner = s3d.at(
        s3d.extrude("bottom rail", s3d.rect(w - tongue, wall), lip, both=True),
        x=(xfront + tongue + xback) / 2,
        y=d / 2 - wall / 2,
        z=-h / 2 + wall + lip / 2,
    )
    return s3d.join(root, runner, s3d.transform(s3d.copy(runner), mirror="y"))


def fixed_crate_half(name, w=37, d=73, h=72, rail=6, t=4, rebate=2, groove=5):
    floor = s3d.at(s3d.extrude(name, s3d.rect(w, d), t, both=True), z=-h / 2 + t / 2)
    post = s3d.at(
        s3d.extrude("post", s3d.rect(rail, rail), h, both=True),
        x=-w / 2 + rail / 2,
        y=-d / 2 + rail / 2,
    )
    notch = s3d.at(
        s3d.extrude("rebate", s3d.rect(rebate, rebate), h, both=True),
        x=-w / 2 + rail - rebate / 2,
        y=-d / 2 + rail - rebate / 2,
    )
    post = s3d.cut(post, notch)
    other = s3d.transform(s3d.copy(post), mirror="y")
    back = s3d.at(
        s3d.extrude("back", s3d.rect(rail, d), rail, both=True),
        x=-w / 2 + rail / 2,
        z=h / 2 - rail / 2,
    )
    notch = s3d.at(
        s3d.extrude("rebate", s3d.rect(rebate, d), rebate, both=True),
        x=-w / 2 + rail - rebate / 2,
        z=h / 2 - rail + rebate / 2,
    )
    back = s3d.cut(back, notch)
    arm = s3d.at(
        s3d.extrude("arm", s3d.rect(w, rail), rail, both=True),
        y=-d / 2 + rail / 2,
        z=h / 2 - rail / 2,
    )
    notch = s3d.at(
        s3d.extrude("rebate", s3d.rect(w, rebate), rebate, both=True),
        y=-d / 2 + rail - rebate / 2,
        z=h / 2 - rail + rebate / 2,
    )
    arm = s3d.cut(arm, notch)
    twin = s3d.transform(s3d.copy(arm), mirror="y")
    lip = s3d.at(
        s3d.extrude("lip", s3d.rect(w, t), rebate, both=True),
        y=-d / 2 + t / 2,
        z=-h / 2 + t + rebate / 2,
    )
    lip_twin = s3d.transform(s3d.copy(lip), mirror="y")
    ledge = s3d.at(
        s3d.extrude("ledge", s3d.rect(t, d), rebate, both=True),
        x=-w / 2 + t / 2,
        z=-h / 2 + t + rebate / 2,
    )
    result = s3d.join(floor, post, other, back, arm, twin, lip, lip_twin, ledge)
    tool = s3d.at(
        s3d.extrude("end groove", s3d.rect(groove, d), rebate, both=True),
        x=w / 2 - groove / 2,
        z=-h / 2 + t / 2,
    )
    return s3d.cut(result, tool)
