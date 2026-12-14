import sand3d as s3d
import math


def hydration_container():
    container_housing = container_housing_body()
    sliding_container = container(container_housing, "sliding_container", x=0.04, y=-15.94, z=9.03)
    return s3d.assembly("hydration_container", container_housing, sliding_container)


def container(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_container = s3d.at(sliding_container_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_container, frame, kind="prismatic", range=(-0.1, 0))
    return sliding_container


def container_housing_body():
    calcium_fluoride_disc_1 = s3d.transform(
        rod("calcium_fluoride_disc_1", d=22, length=2), x=0.04, y=-15.94, z=14.03, rx=0, ry=0, rz=0
    )
    teflonring_1 = s3d.transform(teflonring("teflonring_1"), x=-0.12, y=15.66, z=13.79, rx=0, ry=0, rz=0)
    teflonring_2 = s3d.transform(teflonring("teflonring_2"), x=-0.12, y=15.66, z=14.54, rx=0, ry=0, rz=0)
    seal_disc_1 = s3d.transform(rod("seal_disc_1", d=22, length=1.25), x=-0.12, y=15.66, z=9.54, rx=0, ry=0, rz=0)
    calcium_fluoride_disc_2 = s3d.transform(
        rod("calcium_fluoride_disc_2", d=22, length=2), x=0.04, y=-15.94, z=10.03, rx=0, ry=0, rz=0
    )
    hydrating_ring_1 = s3d.transform(hydrating_ring("hydrating_ring_1"), x=0.04, y=-15.94, z=12.03, rx=0, ry=0, rz=0)
    threaded_container_1 = s3d.transform(
        threaded_container("threaded_container_1"), x=-0.12, y=15.66, z=10.3, rx=0, ry=0, rz=0
    )
    hydrating_ring_2 = s3d.transform(hydrating_ring("hydrating_ring_2"), x=-0.12, y=15.66, z=11.17, rx=0, ry=0, rz=0)
    seal_disc_2 = s3d.transform(rod("seal_disc_2", d=22, length=1.25), x=-0.12, y=15.66, z=12.79, rx=0, ry=0, rz=0)
    teflonring_3 = s3d.transform(teflonring("teflonring_3"), x=0.04, y=-15.94, z=15.4, rx=0, ry=0, rz=0)
    teflonring_4 = s3d.transform(teflonring("teflonring_4"), x=0.04, y=-15.94, z=16.15, rx=0, ry=0, rz=0)
    oring_1 = s3d.transform(oring("oring_1"), x=-0.12, y=15.66, z=7.72, rx=0, ry=0, rz=0)
    deep_lid_piece = s3d.transform(deep_lid("deep_lid"), x=-0.12, y=15.66, z=21.47, rx=0, ry=0, rz=-90)
    return s3d.group(
        "container_housing",
        calcium_fluoride_disc_1,
        teflonring_1,
        teflonring_2,
        seal_disc_1,
        calcium_fluoride_disc_2,
        hydrating_ring_1,
        threaded_container_1,
        hydrating_ring_2,
        seal_disc_2,
        teflonring_3,
        teflonring_4,
        oring_1,
        deep_lid_piece,
    )


def sliding_container_body(name):
    short_lid_piece = s3d.transform(short_lid(f"{name}_short_lid"), x=-0.03, y=0.05, z=13.03, rx=0, ry=0, rz=0)
    oring_piece = s3d.transform(oring(f"{name}_oring"), x=0, y=0, z=-1.2, rx=0, ry=0, rz=0)
    threaded_container_piece = s3d.transform(
        threaded_container(f"{name}_threaded_container"), x=0, y=0, z=1.38, rx=0, ry=0, rz=90
    )
    return s3d.group(name, short_lid_piece, oring_piece, threaded_container_piece)


def rod(name, d=22, length=2):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def teflonring(name):
    ob = s3d.extrude(name, s3d.circle(22.0), 0.75, both=True)
    s3d.hole(ob, 16.0)
    return s3d.at(ob)


def hydrating_ring(name, outer_d=22, upper_bore=20, lower_bore=15.5, inner_shaft=17, height=2):
    profile = [
        (lower_bore / 2, -height / 2),
        (outer_d / 2, -height / 2),
        (outer_d / 2, height / 2),
        (upper_bore / 2, height / 2),
        (upper_bore / 2, 0),
        (inner_shaft / 2, 0),
        (inner_shaft / 2, height / 4),
        (lower_bore / 2, height / 4),
    ]
    return s3d.revolve(name, profile)


def short_lid(
    name,
    d=26.8,
    bore_d=15.9,
    h=11.6,
    pitch=5.25,
    neck_d=22.2,
    spigot_d=23.6,
    groove_d=23.8,
    spigot_h=2.4,
    neck_h=0.8,
    groove_h=2.5,
    bevel=0.4,
):
    bottom = -h / 2 + 0.27
    shoulder = bottom + bevel + spigot_h + neck_h
    groove_bottom = shoulder + pitch - groove_h
    top = bottom + h
    profile = [
        (0, bottom),
        (spigot_d / 2 - bevel, bottom),
        (spigot_d / 2, bottom + bevel),
        (spigot_d / 2, shoulder - neck_h),
        (neck_d / 2, shoulder - neck_h),
        (neck_d / 2, shoulder),
        (d / 2, shoulder),
        (d / 2, groove_bottom),
        (groove_d / 2, groove_bottom),
        (groove_d / 2, groove_bottom + groove_h),
        (d / 2, groove_bottom + groove_h),
        (d / 2, top),
        (0, top),
    ]
    return axial_bore(s3d.revolve(name, profile), bore_d)


def axial_bore(lid, diameter):
    return s3d.hole(lid, diameter)


def threaded_container(
    name,
    outer_d=27.9,
    height=20,
    bore_d=22.9,
    bore_depth=9.8,
    throat_d=15.5,
    floor_h=6.5,
    lip_d=23.3,
    lip_depth=2.7,
    relief_d=24.7,
    relief_h=1,
    slot_w=3.2,
    slot_h=4,
    slot_r=10.84,
    z_shift=-0.28,
):
    body = s3d.at(s3d.extrude(name, s3d.circle(outer_d), height, both=True), z=z_shift)
    top = z_shift + height / 2
    stepped_bore(body, throat_d, bore_d, height - floor_h, lip_d, lip_depth, relief_d, relief_h, top)
    bottom_slots(body, slot_w, slot_h, slot_r, outer_d, z_shift - height / 2)
    return body


def stepped_bore(body, throat_d, bore_d, depth, lip_d, lip_depth, relief_d, relief_h, top):
    s3d.hole(body, throat_d)
    s3d.hole(body, bore_d, depth=depth, on=s3d.Frame((0, 0, top)))
    s3d.hole(body, lip_d, depth=lip_depth, on=s3d.Frame((0, 0, top)))
    s3d.hole(body, relief_d, depth=relief_h, on=s3d.Frame((0, 0, top - lip_depth)))


def bottom_slots(body, width, height, radius, outer_d, bottom):
    tool = s3d.box("bottom_slot", outer_d / 2 - radius + width, width, height)
    s3d.cut(body, s3d.at(tool, on=s3d.ring(4, radius).move(z=bottom)))


def oring(name, ring_diameter=20.2, section=2.4):
    return s3d.at(s3d.torus(name, ring_diameter, section), z=-section / 2)


def deep_lid(
    name,
    d=26.8,
    h=13.1,
    bore_d=15.9,
    foot_d=22,
    neck_d=22.2,
    thread_d=23.6,
    groove_d=23.8,
    foot_h=1.5,
    thread_h=2.4,
    neck_h=0.8,
    groove_h=2.5,
    flange_h=3,
    bevel=0.4,
):
    bottom = -h / 2
    foot_top = bottom + foot_h
    belt_bottom = foot_top + bevel
    belt_top = belt_bottom + thread_h
    flange_bottom = belt_top + neck_h
    groove_bottom = flange_bottom + flange_h
    groove_top = groove_bottom + groove_h
    radius = d / 2
    root = neck_d / 2
    crest = thread_d / 2
    tooth_pitch = thread_h / 3
    outline = [
        (0, bottom),
        (foot_d / 2, bottom),
        (foot_d / 2, foot_top),
        (crest - bevel, foot_top),
        (crest, belt_bottom),
    ]
    for i in range(3):
        z = belt_bottom + i * tooth_pitch
        outline.extend([(root, z + tooth_pitch / 2), (crest, z + tooth_pitch)])
    outline.extend(
        [
            (root, belt_top),
            (root, flange_bottom),
            (radius, flange_bottom),
            (radius, groove_bottom),
            (groove_d / 2, groove_bottom),
            (groove_d / 2, groove_top),
            (radius, groove_top),
            (radius, h / 2),
            (0, h / 2),
        ]
    )
    return bore(s3d.revolve(name, outline), bore_d)


def bore(ob, diameter):
    return s3d.hole(ob, diameter)
