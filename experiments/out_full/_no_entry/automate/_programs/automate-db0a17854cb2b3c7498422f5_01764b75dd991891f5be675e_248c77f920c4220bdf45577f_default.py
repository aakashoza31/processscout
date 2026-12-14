import math
import sand3d as s3d


def ventilated_enclosure():
    housing_base = housing_base_body()
    lid_carriage = carriage(housing_base, "lid_carriage", x=0.03, y=0.02, z=28)
    return s3d.assembly("ventilated_enclosure", housing_base, lid_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lid_carriage = s3d.at(lid_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", lid_carriage, frame, kind="prismatic", range=(-43.2, 0))
    return lid_carriage


def housing_base_body():
    vented_housing_piece = s3d.transform(vented_housing("vented_housing"), x=0.03, y=0.02, z=15, rx=0, ry=0, rz=0)
    return s3d.group("housing_base", vented_housing_piece)


def lid_carriage_body(name):
    enclosure_lid_piece = s3d.transform(enclosure_lid(f"{name}_piece"), x=0, y=0, z=16.22, rx=0, ry=0, rz=0)
    return s3d.group(name, enclosure_lid_piece)


def vented_housing(name, w=44, d=59, h=30, t=2, vent_pitch=2.25, vent_h=1, rim_h=5):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = s3d.pocket(body, s3d.rect(w - 2 * t, d - 2 * t), depth=h - t, on=body.face("top"))
    body = bottom_reliefs(body, w, d, h, t)
    body = vent_banks(body, w, d, h, t, vent_pitch, vent_h)
    body = retaining_rim(body, w, d, h, t, rim_h)
    return body


def bottom_reliefs(body, w, d, h, t):
    frames = s3d.grid(1, 3, 0, 20.5, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)))
    return s3d.pocket(body, s3d.rect(w - 2 * t, 14), depth=t / 2, on=frames)


def vent_banks(body, w, d, h, t, pitch, slot_h):
    bank = (w - 5 * t) / 2
    front = s3d.Frame((0, -d / 2, -h / 2 + 4.5), normal=(0, -1, 0))
    back = s3d.Frame((0, d / 2, -h / 2 + 4.5), normal=(0, 1, 0))
    body = s3d.pocket(
        body, s3d.rect(bank, slot_h), depth=t, on=s3d.grid(2, 8, bank + t, pitch, on=front.move(y=pitch * 7 / 2))
    )
    body = s3d.pocket(
        body, s3d.rect(bank, slot_h), depth=t, on=s3d.grid(2, 4, bank + t, pitch, on=back.move(y=pitch * 3 / 2))
    )
    upper = back.move(y=pitch * 5.5)
    body = s3d.pocket(body, s3d.rect(12, slot_h), depth=t, on=s3d.grid(1, 4, 0, pitch, on=upper.move(x=12)))
    body = s3d.pocket(body, s3d.rect(8, slot_h), depth=t, on=s3d.grid(1, 4, 0, pitch, on=upper.move(x=-14)))
    return s3d.pocket(body, s3d.rect(12, 8, r=t), depth=t, on=s3d.Frame((2, d / 2, 3), normal=(0, 1, 0)))


def retaining_rim(body, w, d, h, t, rim_h):
    rim = s3d.at(s3d.extrude("retaining rim", s3d.rect(w - 2 * t, d - 2 * t), rim_h), z=h / 2 - t - rim_h)
    tool = s3d.at(
        s3d.extrude("rim opening", s3d.rect(w - 2 * t, d - 2 * t), rim_h, taper=math.degrees(math.atan(t / rim_h))),
        z=h / 2 - t - rim_h,
    )
    rim = s3d.cut(rim, tool)
    return s3d.join(body, rim)


def enclosure_lid(name, w=39, d=54, t=2, bore_d=28, recess_r=20.31, latch_w=9, latch_l=7.5, latch_gap=4):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    underside_recess(plate, bore_d, t)
    latch_recesses(plate, t, recess_r, latch_w, latch_l, latch_gap)
    return plate


def underside_recess(plate, diameter, t):
    s3d.hole(plate, diameter, depth=t / 2, on=s3d.bbox(plate, "-Z"))
    cap = s3d.at(s3d.sphere("central hollow", diameter / 2), z=-diameter / 2 + t / 2)
    s3d.cut(plate, cap)


def latch_recesses(plate, t, r, width, length, gap):
    profile = s3d.poly([(-width / 2, t / 2), (width / 2, 0), (width / 2, t), (-width / 2, t)])
    ramp = s3d.at(s3d.extrude("latch ramp", profile, length, both=True), rx=90, x=-(width + gap) / 2)
    other = s3d.transform(s3d.copy(ramp), mirror="x")
    ramps = s3d.at(ramp, on=s3d.grid(1, 2, 0, 2 * r).move(x=-(width + gap) / 2), rx=90)
    opposites = s3d.at(other, on=s3d.grid(1, 2, 0, 2 * r).move(x=(width + gap) / 2), rx=90)
    s3d.cut(plate, ramps, opposites)
