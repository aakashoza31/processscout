import math

import sand3d as s3d


def saw_blade_alone():
    b0 = saw_blade_body()
    return s3d.assembly("saw_blade_alone", b0)


def saw_blade_body():
    return s3d.group(
        "saw_blade_body",
        s3d.transform(saw_blade("saw_blade"), x=0, y=0, z=5.72, rx=0, ry=0, rz=0),
    )


def saw_blade(name, w=125, h=100, t=10, bank_w=20, bank_pitch=26.25, tooth_pitch=3.2, hole_d=5.5):
    shoulder = h / 2 - t
    outer = s3d.poly([(-w / 2, shoulder), (w / 2, shoulder), (w * 0.3, -h / 2), (-w * 0.3, -h / 2)])
    frame = s3d.extrude(name, outer, t, both=True)
    opening = s3d.poly(
        [
            (-w / 2 + t * 1.625, shoulder - t * 1.25),
            (w / 2 - t * 1.625, shoulder - t * 1.25),
            (w * 0.3 - t * 0.9375, -h / 2 + t * 1.25),
            (-w * 0.3 + t * 0.9375, -h / 2 + t * 1.25),
        ]
    )
    s3d.cut(frame, s3d.extrude("opening", opening, t * 2, both=True))
    mounting_bores(frame, hole_d, w * 0.448, -h / 2 + t * 0.625)
    tooth_banks(frame, bank_w, bank_pitch, tooth_pitch, t, shoulder)
    return frame


def mounting_bores(ob, diameter, pitch, y):
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch).move(y=y))


def tooth_banks(ob, width, pitch, tooth_pitch, t, y):
    bank = s3d.extrude("bank", s3d.rect(width, t), t, both=True)
    bank = s3d.at(bank, y=y + t / 2)
    gap = s3d.extrude("gullet", s3d.rect(tooth_pitch / 2, t * 0.6), t * 2, both=True)
    s3d.cut(bank, s3d.at(gap, on=s3d.grid(6, 1, tooth_pitch).move(y=y + t * 0.7)))
    s3d.join(ob, s3d.at(bank, on=s3d.grid(5, 1, pitch)))
    return ob
