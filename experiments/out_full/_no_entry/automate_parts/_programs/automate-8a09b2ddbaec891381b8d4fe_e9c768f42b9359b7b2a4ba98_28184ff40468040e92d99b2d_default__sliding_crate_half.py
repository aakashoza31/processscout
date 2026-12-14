import math

import sand3d as s3d


def sliding_crate_half_alone():
    b0 = sliding_crate_half_body()
    return s3d.assembly("sliding_crate_half_alone", b0)


def sliding_crate_half_body():
    return s3d.group(
        "sliding_crate_half_body",
        s3d.transform(
            sliding_crate_half("sliding_crate_half"), x=0, y=0, z=38.37, rx=0, ry=0, rz=0
        ),
    )


def sliding_crate_half(
    name, w=42, d=73, h=72, wall=4, lip=2, tongue=4.5, floor_step=0.82, pin_d=2.9
):
    xback = w / 2 - 0.5
    xfront = xback - w
    root = s3d.at(
        s3d.extrude(name, s3d.rect(w - tongue, d), wall, both=True),
        x=(xback + xfront + tongue) / 2,
        z=-h / 2 + wall / 2,
    )
    tab = s3d.at(
        s3d.extrude(
            "sliding tongue", s3d.rect(tongue, d - 2 * wall), wall - 2 * floor_step, both=True
        ),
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
