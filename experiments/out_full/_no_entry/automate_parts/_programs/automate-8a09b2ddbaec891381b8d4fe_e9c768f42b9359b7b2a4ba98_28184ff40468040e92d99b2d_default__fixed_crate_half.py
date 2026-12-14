import math

import sand3d as s3d


def fixed_crate_half_alone():
    b0 = fixed_crate_half_body()
    return s3d.assembly("fixed_crate_half_alone", b0)


def fixed_crate_half_body():
    return s3d.group(
        "fixed_crate_half_body",
        s3d.transform(fixed_crate_half("fixed_crate_half"), x=0, y=0, z=38.37, rx=0, ry=0, rz=0),
    )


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
