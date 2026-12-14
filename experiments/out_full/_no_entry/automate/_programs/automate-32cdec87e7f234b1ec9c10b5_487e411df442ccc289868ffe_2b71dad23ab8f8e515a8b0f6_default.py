import sand3d as s3d


def sliding_pin_block_assembly():
    block_base = block_base_body()
    pin_slider = slider(block_base, "pin_slider", x=0.04, y=78.76, z=95.69, ry=-90)
    return s3d.assembly("sliding_pin_block_assembly", block_base, pin_slider, pin_slider=pin_slider)


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_slider = s3d.at(pin_slider_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", pin_slider, frame, kind="prismatic", range=(-12.7, 12.7))
    return pin_slider


def block_base_body():
    machined_block_piece = machined_block("machined_block_piece")
    machined_block_piece = s3d.transform(machined_block_piece, x=-6.63, y=-0.02, z=76.21, rx=0, ry=0, rz=0)
    return s3d.group("block_base", machined_block_piece)


def pin_slider_body(name):
    cross_pin_piece = cross_pin(f"{name}_piece")
    cross_pin_piece = s3d.transform(cross_pin_piece, x=0, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, cross_pin_piece)


def machined_block(
    name,
    w=76.2,
    d=209.92,
    h=152.4,
    slab_depth=158.75,
    slab_y=-6.535,
    end_t=19.05,
    crown_z=20.18,
    crown_pitch=24.69,
    lobe_d=12.58,
    arch_d=107.45,
    outer_d=112.29,
):
    core = s3d.at(s3d.extrude(name, s3d.rect(2 * w / 3, slab_depth), h, both=True), x=-w / 6, y=slab_y)
    end = s3d.at(
        end_profile("rear_end", w / 3, crown_pitch, crown_z, lobe_d, arch_d, outer_d),
        rx=90,
        rz=90,
        x=w / 3,
        y=78.82,
    )
    front = s3d.at(
        end_profile("front_end", end_t, crown_pitch, crown_z, lobe_d, arch_d, outer_d),
        rx=90,
        x=-6.72,
        y=-95.18,
    )
    return s3d.join(core, end, front)


def end_profile(name, thickness, pitch, z, lobe_d, arch_d, outer_d):
    head = s3d.extrude(
        name,
        s3d.poly(
            [
                (-pitch / 2, z - lobe_d),
                (pitch / 2, z - lobe_d),
                (pitch / 2, z + lobe_d),
                (-pitch / 2, z + lobe_d),
            ]
        ),
        thickness,
        both=True,
    )
    lobes = s3d.at(
        s3d.extrude("lobes", s3d.circle(lobe_d), thickness, both=True),
        on=s3d.grid(2, 1, pitch),
        y=z,
    )
    s3d.join(head, lobes)
    s3d.hole(head, 28.58, on=(0, 43.01))
    tooth = s3d.extrude(
        "tooth",
        s3d.poly([(-lobe_d / 2, z), (lobe_d / 2, z), (lobe_d / 2 * 0.75, 0), (-lobe_d / 2 * 0.75, 0)]),
        thickness,
        both=True,
    )
    s3d.join(head, tooth)
    arm = s3d.at(s3d.extrude("arm", s3d.circle(outer_d), thickness, both=True), x=-30, y=-16.28)
    s3d.hole(arm, arch_d, on=s3d.Frame((-30.69, -25.38, thickness / 2)))
    clip = s3d.at(
        s3d.extrude("limit", s3d.rect(outer_d / 2, outer_d / 2), thickness * 2, both=True),
        x=outer_d / 4,
        y=z - outer_d / 4,
    )
    arm = s3d.intersect(arm, clip)
    twin = s3d.transform(s3d.copy(arm), mirror="x")
    s3d.join(head, arm, twin)
    s3d.hole(head, 12.7, on=(0, 19.48))
    return head


def cross_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.7), 127.0, both=True), rx=90)
