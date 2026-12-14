import math
import sand3d as s3d


def pole_saw():
    pole_support = pole_support_body()
    blade_carriage = carriage(pole_support, "blade_carriage", x=-0.05, y=-5.22, z=22.96, rx=90)
    return s3d.assembly("pole_saw", pole_support, blade_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    blade_carriage = s3d.at(blade_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", blade_carriage, frame, kind="prismatic", range=(-4.4, 4))
    s3d.joint(f"{name}_spin", blade_carriage, frame, kind="continuous")
    return blade_carriage


def pole_support_body():
    extension_pole_piece = s3d.transform(extension_pole("pole_support_extension_pole"), x=-0.05, y=-0.02, z=9.96, ry=90)
    blade_yoke_piece = s3d.transform(blade_yoke("pole_support_blade_yoke"), x=-0.05, y=-0.02, z=13.49, rx=90, rz=90)
    return s3d.group("pole_support", extension_pole_piece, blade_yoke_piece)


def blade_carriage_body(name):
    piece = s3d.transform(saw_blade(f"{name}_piece"), x=28, y=43.75, z=-5)
    return s3d.group(name, piece)


def extension_pole(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.82), 520.0, both=True))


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


def blade_yoke(name, w=19.9, d=26.95, t=8, pin_d=5.4, pin_pitch=15.5, inner_d=13.5):
    cy = (w - d) / 2
    top = d / 2
    step = top - t
    tip = pin_pitch - w / 2
    outline = s3d.poly(
        [
            (w / 2, cy),
            (w / 2, top),
            (tip, top),
            (tip, step),
            (inner_d / 2, step),
            (inner_d / 2, cy),
            s3d.arc(center=(0, cy), r=inner_d / 2, start=0, end=-180),
            (-inner_d / 2, step),
            (-tip, step),
            (-tip, top),
            (-w / 2, top),
            (-w / 2, cy),
            s3d.arc(center=(0, cy), r=w / 2, start=180, end=360),
        ]
    )
    body = s3d.extrude(name, outline, t, both=True)
    return pin_bore(body, w, top - t / 2, pin_d)


def pin_bore(body, width, y, diameter):
    side = s3d.Frame((width / 2, y, 0), normal=(1, 0, 0))
    return s3d.hole(body, diameter, on=side, depth=width)
