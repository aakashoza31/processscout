import math

import sand3d as s3d


def perforated_backplate_alone():
    b0 = perforated_backplate_body()
    return s3d.assembly("perforated_backplate_alone", b0)


def perforated_backplate_body():
    return s3d.group(
        "perforated_backplate_body",
        s3d.transform(
            perforated_backplate("perforated_backplate"), x=0, y=0, z=26.54, rx=0, ry=0, rz=0
        ),
    )


def perforated_backplate(
    name,
    w=28.08,
    t=3.01,
    h=53.08,
    panel_w=24,
    panel_h=30,
    recess=2,
    pitch=1,
    rib_h=0.75,
    bore_d=9.1,
    bolt_d=3.4,
    bolt_r=8,
    bore_z=12.5,
    slot_l=19,
    slot_d=3.4,
    slot_pitch=16,
):
    shoulder = w / 2 - bolt_r
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - bolt_r),
            (shoulder, h / 2),
            (-shoulder, h / 2),
            (-w / 2, h / 2 - bolt_r),
        ],
        fillet=t / 2,
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = panel_recess(plate, panel_w, panel_h, t, recess, pitch, rib_h, h)
    back = s3d.Frame((0, 0, t / 2))
    s3d.hole(plate, bore_d, on=back.move(y=bore_z))
    s3d.hole(plate, bolt_d, on=s3d.ring(6, bolt_r, start=90, on=back.move(y=bore_z)))
    s3d.pocket(
        plate,
        s3d.slot(slot_l, slot_d),
        on=s3d.grid(2, 1, slot_pitch, on=back.move(y=-h / 2 + panel_h / 2)).turn(rz=90),
    )
    return s3d.at(plate, rx=90)


def panel_recess(plate, width, height, thickness, depth, pitch, rib_h, h):
    front = s3d.Frame((0, -h / 2 + height / 2, -thickness / 2), normal=(0, 0, -1), up=(0, 1, 0))
    s3d.pocket(plate, s3d.rect(width, height), depth=depth, on=front)
    triangle = s3d.poly([(-pitch * 0.4, pitch / 90), (0, -rib_h), (pitch * 0.4, pitch / 90)])
    rib = s3d.extrude("rib", triangle, width, both=True)
    rib = s3d.at(rib, rx=90, rz=90)
    rows = s3d.grid(
        1,
        int(height / pitch),
        0,
        pitch,
        on=s3d.Frame((0, -h / 2 + height / 2, -thickness / 2 + depth)),
    )
    return s3d.join(plate, s3d.at(rib, on=rows))
