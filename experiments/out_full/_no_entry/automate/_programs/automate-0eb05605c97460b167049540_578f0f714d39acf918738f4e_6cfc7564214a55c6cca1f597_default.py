import sand3d as s3d
import math


def timing_belt_wire_assembly():
    belt_carrier = belt_carrier_body()
    wire_a = sliding_spinning_steel_wire(belt_carrier, "wire_a", x=-0.36, y=-9.62, z=2.96, rx=90, ry=6.29, rz=-90)
    wire_b = sliding_spinning_steel_wire(belt_carrier, "wire_b", x=0.27, y=9.58, z=2.96, ry=-90)
    wire_c = sliding_spinning_steel_wire(belt_carrier, "wire_c", x=0.27, y=8.38, z=2.96, ry=-90)
    wire_d = sliding_spinning_steel_wire(belt_carrier, "wire_d", x=-0.19, y=-7.22, z=2.96, rx=90, ry=-42.33, rz=-90)
    wire_e = sliding_spinning_steel_wire(belt_carrier, "wire_e", x=-0.18, y=-12.02, z=2.96, ry=-90)
    wire_f = sliding_spinning_steel_wire(belt_carrier, "wire_f", x=0.28, y=7.18, z=2.96, ry=-90)
    wire_g = sliding_spinning_steel_wire(belt_carrier, "wire_g", x=-0.11, y=-10.82, z=2.96, rx=90, ry=6.59, rz=-90)
    wire_h = sliding_spinning_steel_wire(belt_carrier, "wire_h", x=-0.39, y=-8.42, z=2.96, rx=90, ry=-54.31, rz=-90)
    wire_i = sliding_spinning_steel_wire(belt_carrier, "wire_i", x=0.24, y=11.98, z=2.96, ry=-90)
    wire_j = sliding_spinning_steel_wire(belt_carrier, "wire_j", x=0.31, y=10.78, z=2.96, ry=-90)
    return s3d.assembly(
        "timing_belt_wire_assembly",
        belt_carrier,
        wire_a,
        wire_b,
        wire_c,
        wire_d,
        wire_e,
        wire_f,
        wire_g,
        wire_h,
        wire_i,
        wire_j,
    )


def sliding_spinning_steel_wire(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wire = s3d.at(steel_wire_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", wire, frame, kind="prismatic", range=(-4, 4))
    s3d.joint(f"{name}_spin", wire, frame, kind="continuous")
    return wire


def belt_carrier_body():
    plate_1 = s3d.transform(mounting_plate("mounting_plate_1"), x=0.28, y=-0.02, z=5.46)
    plate_2 = s3d.transform(mounting_plate("mounting_plate_2"), x=0.28, y=-0.02, z=7.46)
    belt = s3d.transform(toothed_timing_belt("toothed_timing_belt"), x=0.28, y=-0.02, z=2.21)
    return s3d.group("belt_carrier", plate_1, plate_2, belt)


def steel_wire_body(name):
    piece = steel_wire(f"{name}_piece")
    piece = s3d.transform(piece, rx=90)
    return s3d.group(name, piece)


def steel_wire(name):
    return s3d.at(s3d.extrude(name, s3d.circle(0.5), 40.0, both=True), rx=90)


def mounting_plate(name, w=31.3, d=25, t=2, bore_d=2.5, pitch=5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(3, 1, pitch))
    return plate


def toothed_timing_belt(
    name, length=31.3, width=25, height=4.5, band=6, pitch=10, tooth_root=6, tooth_tip=3.5, bore=0.5
):
    skin = bore
    web = 2
    root_z = height / 2 - web
    belt = s3d.at(s3d.extrude(name, s3d.rect(length, width), skin, both=True), z=(height - skin) / 2)
    edge = s3d.at(
        s3d.extrude("edge_web", s3d.rect(length, band), web, both=True), y=(width - band) / 2, z=(height - web) / 2
    )
    tooth = tooth_profile(tooth_root, tooth_tip, root_z + height / 2, band, bore)
    teeth = s3d.at(tooth, on=s3d.grid(3, 1, pitch), y=(width - band) / 2, z=root_z)
    edge = s3d.join(edge, teeth)
    edge = cord_bores(edge, length, width, band, bore, root_z + bore)
    other = s3d.transform(s3d.copy(edge), mirror="y")
    belt = s3d.join(belt, edge, other)
    s3d.hole(belt, 2, on=s3d.grid(3, 1, pitch / 2))
    return belt


def tooth_profile(root, tip, depth, band, radius):
    profile = s3d.poly([(-root / 2, 0), (-tip / 2, -depth), (tip / 2, -depth), (root / 2, 0)], fillet=radius)
    return s3d.at(s3d.extrude("tooth", profile, band, both=True), rx=90)


def cord_bores(edge, length, width, band, diameter, z):
    frame = s3d.Frame((length / 2, (width - band) / 2, z), normal=(1, 0, 0))
    return s3d.hole(edge, diameter, on=s3d.grid(5, 1, band / 5, on=frame))
