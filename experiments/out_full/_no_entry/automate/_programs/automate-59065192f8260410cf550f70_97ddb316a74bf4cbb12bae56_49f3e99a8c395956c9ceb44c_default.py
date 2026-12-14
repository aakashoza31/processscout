import math
import sand3d as s3d


def rack_and_slider():
    part_a = part_a_body()
    pin_slider = slider(part_a, "pin_slider", x=89.96, y=3.05, z=39.95)
    return s3d.assembly("rack_and_slider", part_a, pin_slider)


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_slider = s3d.at(pin_slider_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", pin_slider, frame, kind="prismatic", range=(-8, 8))
    return pin_slider


def part_a_body():
    toothed_rack_piece = s3d.at(toothed_rack("part_a_body_piece"), x=-0.04, y=-1.95, z=41.8, rx=0, ry=0, rz=0)
    return s3d.group("part_a_body", toothed_rack_piece)


def pin_slider_body(name):
    pin_slider_piece = guide_pin(f"{name}_piece")
    return s3d.group(name, pin_slider_piece)


def toothed_rack(
    name,
    length=224,
    depth=10,
    height=24,
    pitch=20,
    bore_d=8,
    slot_outer=18,
    slot_inner=12,
    rim=2,
    tab_length=12,
    mount_d=4,
):
    core_length = length - 2 * tab_length
    base = s3d.extrude(name, s3d.rect(core_length, depth), height, both=True)
    tab = s3d.at(
        s3d.extrude("ear", s3d.rect(tab_length, depth / 2), height / 2, both=True),
        x=(core_length + tab_length) / 2,
        y=-depth / 4,
        z=-height / 4,
    )
    s3d.join(base, tab, s3d.transform(s3d.copy(tab), mirror="x"))
    scallops(base, pitch, bore_d, depth)
    reliefs(base, pitch, slot_outer, slot_inner, height - 2 * rim, depth)
    mounting(base, core_length, tab_length, depth, height, mount_d)
    return base


def scallops(ob, pitch, diameter, depth):
    s3d.hole(ob, diameter, on=s3d.grid(10, 1, pitch, 0, on=s3d.Frame((0, depth / 2, 0))))


def reliefs(ob, pitch, outer, inner, height, depth):
    tool = s3d.extrude("annular_relief", s3d.circle(outer), height, both=True)
    s3d.hole(tool, inner)
    s3d.cut(ob, s3d.at(tool, on=s3d.grid(10, 1, pitch, 0, on=s3d.Frame((0, depth / 2, 0)))))


def mounting(ob, core_length, tab_length, depth, height, diameter):
    frame = s3d.Frame((0, 0, -height / 4), normal=(0, 1, 0))
    s3d.hole(ob, diameter, csk=(depth, 90), on=s3d.grid(2, 1, core_length + tab_length, 0, on=frame))


def guide_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 80.0, both=True))
