import sand3d as s3d
import math


def pin_linkage():
    fixed_pin = fixed_pin_body()
    link_carriage = link(fixed_pin, "link_carriage", x=-0.4, y=-0.71, z=29.4, ry=45)
    left_pin_carriage = pin(link_carriage, "left_pin_carriage", x=3.54, y=-37.2, z=-2.66, ry=45)
    right_pin_carriage = pin(link_carriage, "right_pin_carriage", y=38.2, z=-6.2, ry=-45)
    return s3d.assembly("pin_linkage", fixed_pin, link_carriage, left_pin_carriage, right_pin_carriage)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_carriage = s3d.at(link_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", link_carriage, frame, kind="prismatic", range=(0, 10))
    return link_carriage


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_carriage = s3d.at(pin_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", pin_carriage, frame, kind="prismatic", range=(-5, 5))
    return pin_carriage


def fixed_pin_body():
    piece = s3d.transform(cylindrical_pin("cylindrical_pin_1"), x=-0.4, y=-0.71, z=29.4, rx=90, ry=45, rz=0)
    return s3d.group("fixed_pin", piece)


def link_carriage_body(name):
    piece = s3d.transform(three_bore_link(f"{name}_piece"), x=0, y=0.7, z=-6.2, rx=0, ry=-45, rz=0)
    return s3d.group(name, piece)


def pin_carriage_body(name):
    piece = s3d.transform(cylindrical_pin(f"{name}_piece"), x=0, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def cylindrical_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 50.0, both=True), rx=90)


def three_bore_link(name, w=30, length=100, h=30, bore_d=20, pitch=37.7):
    thickness = h / 3
    transition = length / 2
    pad_length = (length - transition) / 2
    mid_scale = math.sqrt(0.5)
    strap = s3d.loft(
        name,
        s3d.rect(w, thickness),
        s3d.at(s3d.rect(w * mid_scale, thickness * mid_scale), z=transition / 2, rz=-45),
        s3d.at(s3d.rect(w, thickness), z=transition, rz=-90),
    )
    strap = s3d.at(strap, rx=90, y=transition / 2)
    end = s3d.extrude("flat_end", s3d.rect(w, pad_length), thickness, both=True)
    end = s3d.at(end, y=(length + transition) / 4)
    upright = s3d.extrude("upright_end", s3d.rect(thickness, pad_length), h, both=True)
    upright = s3d.at(upright, y=-(length + transition) / 4)
    strap = s3d.join(strap, end, upright)
    return radial_bores(strap, bore_d, pitch)


def radial_bores(ob, diameter, pitch):
    s3d.hole(ob, diameter, on=s3d.Frame((0, pitch, 0)))
    s3d.hole(ob, diameter, on=s3d.Frame((0, -pitch, 0), normal=(1, 0, 0)))
    s3d.hole(ob, diameter, on=s3d.Frame().turn(ry=45))
    return ob
