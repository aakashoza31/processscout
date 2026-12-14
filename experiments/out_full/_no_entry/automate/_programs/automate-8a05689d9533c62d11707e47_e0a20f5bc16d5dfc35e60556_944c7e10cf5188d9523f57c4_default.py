import math
import sand3d as s3d


def hydration_chamber_assembly():
    fixed_chamber_group = fixed_chamber_group_body()
    sliding_lid_group = hydration_chamber_lid(fixed_chamber_group, "sliding_lid_group", x=0.14, y=-15.84, z=9.03)
    return s3d.assembly("hydration_chamber_assembly", fixed_chamber_group, sliding_lid_group)


def hydration_chamber_lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_lid_group = s3d.at(sliding_lid_group_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_lid_group, frame, kind="prismatic", range=(-0.1, 0))
    return sliding_lid_group


def fixed_chamber_group_body():
    sealing_disc_1 = s3d.transform(rod("sealing_disc_1_piece", d=22, length=2), x=0.14, y=-15.84, z=14.03)
    ptfe_washer_1 = s3d.transform(ptfe_washer("ptfe_washer_1_piece"), x=-0.02, y=15.76, z=13.79)
    ptfe_washer_2 = s3d.transform(ptfe_washer("ptfe_washer_2_piece"), x=-0.02, y=15.76, z=14.54)
    spacer_disc_1 = s3d.transform(rod("spacer_disc_1_piece", d=22, length=1.25), x=-0.02, y=15.76, z=9.54)
    sealing_disc_2 = s3d.transform(rod("sealing_disc_2_piece", d=22, length=2), x=0.14, y=-15.84, z=10.03)
    ptfe_washer_3 = s3d.transform(ptfe_washer("ptfe_washer_3_piece"), x=0.14, y=-15.84, z=15.4)
    stepped_seal_ring_1 = s3d.transform(stepped_seal_ring("stepped_seal_ring_1_piece"), x=0.14, y=-15.84, z=12.03)
    hydration_chamber_1 = s3d.transform(hydration_chamber("hydration_chamber_1_piece"), x=-0.02, y=15.76, z=10.3)
    stepped_seal_ring_2 = s3d.transform(stepped_seal_ring("stepped_seal_ring_2_piece"), x=-0.02, y=15.76, z=11.17)
    spacer_disc_2 = s3d.transform(rod("spacer_disc_2_piece", d=22, length=1.25), x=-0.02, y=15.76, z=12.79)
    ptfe_washer_4 = s3d.transform(ptfe_washer("ptfe_washer_4_piece"), x=0.14, y=-15.84, z=16.15)
    oring_seal_1 = s3d.transform(oring_seal("oring_seal_1_piece"), x=-0.02, y=15.76, z=7.72)
    thick_chamber_lid_1 = s3d.transform(thick_chamber_lid("thick_chamber_lid_piece"), x=-0.02, y=15.76, z=21.47, rz=-90)
    return s3d.group(
        "fixed_chamber_group",
        sealing_disc_1,
        ptfe_washer_1,
        ptfe_washer_2,
        spacer_disc_1,
        sealing_disc_2,
        ptfe_washer_3,
        stepped_seal_ring_1,
        hydration_chamber_1,
        stepped_seal_ring_2,
        spacer_disc_2,
        ptfe_washer_4,
        oring_seal_1,
        thick_chamber_lid_1,
    )


def sliding_lid_group_body(name):
    chamber_lid_piece = s3d.transform(chamber_lid(f"{name}_chamber_lid"), x=-0.03, y=0.05, z=13.03)
    oring_seal_piece = s3d.transform(oring_seal(f"{name}_oring_seal"), x=0, y=0, z=-1.2)
    hydration_chamber_piece = s3d.transform(hydration_chamber(f"{name}_hydration_chamber"), x=0, y=0, z=1.38, rz=90)
    return s3d.group(name, chamber_lid_piece, oring_seal_piece, hydration_chamber_piece)


def rod(name, d=22, length=2):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def ptfe_washer(name):
    ob = s3d.extrude(name, s3d.circle(22.0), 0.75, both=True)
    s3d.hole(ob, 16.0)
    return s3d.at(ob)


def stepped_seal_ring(name, outer_d=22.4, bore_d=15.5, lip_d=17, groove_d=20, height=2):
    outer_r = outer_d / 2
    bore_r = bore_d / 2
    lip_r = lip_d / 2
    groove_r = groove_d / 2
    bottom = -height / 2
    top = height / 2
    groove_bottom = bottom + height / 2
    lip_bottom = groove_bottom
    lip_top = lip_bottom + height / 4
    bore_top = bottom + height * 0.75
    section = [
        (bore_r, bottom),
        (outer_r, bottom),
        (outer_r, top),
        (groove_r, top),
        (groove_r, groove_bottom),
        (lip_r, lip_bottom),
        (lip_r, lip_top),
        (bore_r, bore_top),
    ]
    return s3d.revolve(name, section)


def chamber_lid(
    name,
    d=27,
    bore_d=15.5,
    h=11.6,
    neck_d=24,
    spigot_d=23.8,
    relief_d=22.2,
    flange_t=2.5,
    groove_h=2.5,
    lower_t=3,
    relief_h=0.8,
    bevel=0.4,
    pitch=1,
    datum=0.27,
):
    shoulder = h - flange_t - groove_h - lower_t
    root = spigot_d / 2 - bevel * 2
    crest = spigot_d / 2
    profile = [
        (0, 0),
        (crest - bevel, 0),
        (crest, bevel),
        (root, pitch / 2),
        (crest, pitch),
        (root, pitch * 1.5),
        (crest, pitch * 2),
        (root, pitch * 2.5),
        (crest, shoulder - relief_h),
        (relief_d / 2, shoulder - relief_h),
        (relief_d / 2, shoulder),
        (d / 2, shoulder),
        (d / 2, shoulder + lower_t),
        (neck_d / 2, shoulder + lower_t),
        (neck_d / 2, h - flange_t),
        (d / 2, h - flange_t),
        (d / 2, h),
        (0, h),
    ]
    lid = s3d.at(s3d.revolve(name, s3d.poly(profile)), z=datum - h / 2)
    return axial_bore(lid, bore_d)


def axial_bore(part, diameter):
    return s3d.hole(part, diameter, on=part.face("top"))


def hydration_chamber(
    name,
    diameter=28,
    height=20,
    bore_d=22.5,
    lower_bore=15,
    shoulder=6.5,
    rim_bore=23.1,
    rim_depth=2.7,
    slot_width=3,
    slot_depth=3.5,
    center_z=-0.28,
):
    chamber = s3d.at(s3d.extrude(name, s3d.circle(diameter), height, both=True), z=center_z)
    s3d.hole(chamber, lower_bore)
    s3d.hole(chamber, bore_d, depth=height - shoulder, on=s3d.bbox(chamber, "+Z"))
    s3d.hole(chamber, rim_bore, depth=rim_depth, on=s3d.bbox(chamber, "+Z"))
    bottom_slots(chamber, diameter, lower_bore, slot_width, slot_depth)
    return chamber


def bottom_slots(chamber, diameter, lower_bore, width, depth):
    frames = s3d.ring(4, (diameter + lower_bore) / 4, on=s3d.bbox(chamber, "-Z"))
    s3d.pocket(chamber, s3d.rect((diameter - lower_bore) / 2 + width, width), depth=depth, on=frames)


def oring_seal(name, ring_diameter=20.2, section=2.4):
    ring = s3d.torus(name, ring_diameter, section)
    return s3d.at(ring, z=-section / 2)


def thick_chamber_lid(name, d=27, bore_d=15.5, h=13.1):
    r = d / 2
    ri = bore_d / 2
    z = h / 2
    foot = 22 / 2
    ring = 23.8 / 2
    neck = 22.2 / 2
    flange = 24 / 2
    profile = [
        (ri, -z),
        (foot, -z),
        (foot, -5.05),
        (ring, -5.05),
        (ring, -4.65),
        (neck, -4.65),
        (neck, -2.25),
        (12, -2.25),
        (12, -1.45),
        (r, -1.45),
        (r, 1.55),
        (12, 1.55),
        (12, 4.05),
        (r, 4.05),
        (r, z),
        (ri, z),
    ]
    return s3d.revolve(name, profile)
