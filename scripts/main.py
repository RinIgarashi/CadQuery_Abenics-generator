import time
import tqdm
import cadquery as cq
from ocp_vscode import show
from cq_gears import SpurGear

MODULE = 1.0
WIDTH = 10.0

# ------- Spherical Gear -------

SHERICAL_GEAR_TEETH_NUMBER = 36
SHERICAL_GEAR_PITCH_DIAMETER = MODULE * SHERICAL_GEAR_TEETH_NUMBER

spur_gear = SpurGear(module=MODULE, teeth_number=SHERICAL_GEAR_TEETH_NUMBER, width=WIDTH)

gear_body = cq.Workplane("XY").gear(spur_gear).rotate((0, 0, 0), (0, 0, 1), 360 / SHERICAL_GEAR_TEETH_NUMBER / 2)

gear_body_half = gear_body.faces("<Z").transformed(rotate=(0, 90, 0)).split(keepBottom=True)


face_to_revolve = cq.Face.makeFromWires(gear_body_half.faces("<Z").val().outerWire())

spherical_gear = cq.Workplane().add(face_to_revolve).revolve(360, (0, 0, 0), (0, 1, 0))

# cross_spherical_gear = spherical_gear.intersect(spherical_gear.rotate((0, 0, 0), (0, 0, 1), 90))

# -------- Monopole Gear -------

MONOPOLE_GEAR_WIDTH = 7.5
MONOPOLE_GEAR_CHAMFER = 4.0

MONOPOLE_GEAR_TEETH_NUMBER = SHERICAL_GEAR_TEETH_NUMBER / 2
MONOPOLE_GEAR_PITCH_DIAMETER = MODULE * MONOPOLE_GEAR_TEETH_NUMBER

monopole_gear_quarter = (
    cq.Workplane("XY")
    .circle(MONOPOLE_GEAR_PITCH_DIAMETER / 2 + MODULE * 4)
    .extrude(MONOPOLE_GEAR_WIDTH)
    .edges(">Z")
    .chamfer(MONOPOLE_GEAR_CHAMFER)
    .faces("<Z")
    .transformed(rotate=(0, 90, 0))
    .split(keepBottom=True)
    .translate(
        (
            0,
            -(SHERICAL_GEAR_PITCH_DIAMETER + MONOPOLE_GEAR_PITCH_DIAMETER) / 2,
            0,
        )
    )
)

# -------- Cutting Process -------

RESOLUTION = 60
ROTATION_ANGLE_STEP = 360 / RESOLUTION
ORBIT_ANGLE_STEP = 180 / RESOLUTION

print("cutting process")
start_time = time.time()

for _ in tqdm.tqdm(range(RESOLUTION)):
    monopole_gear_quarter = monopole_gear_quarter.cut(spherical_gear)

    monopole_gear_quarter = monopole_gear_quarter.rotate(
        (0, -(SHERICAL_GEAR_PITCH_DIAMETER + MONOPOLE_GEAR_PITCH_DIAMETER) / 2, 0), (0, -(SHERICAL_GEAR_PITCH_DIAMETER + MONOPOLE_GEAR_PITCH_DIAMETER) / 2, 1), -ROTATION_ANGLE_STEP
    )
    spherical_gear = spherical_gear.rotate((0, 0, 0), (0, 0, 1), ORBIT_ANGLE_STEP)

    # show(spherical_gear, monopole_gear_quarter, colors=["burlywood", "lightcoral"])

elapsed_time = time.time() - start_time
print(f"elapsed time: {elapsed_time:.3f} sec")

# ------- Mirror -------

monopole_gear_half = monopole_gear_quarter.mirror(mirrorPlane="XY", union=True)

# show(spherical_gear, monopole_gear_half, colors=["burlywood", "lightcoral"])

monopole_gear = monopole_gear_half.mirror(mirrorPlane="YZ", union=True)

show(spherical_gear, monopole_gear, colors=["burlywood", "lightcoral"])

# ------- Export -------

# save to STL
spherical_gear.val().exportStl("output/spherical_gear.stl", 0.001)
# cross_spherical_gear.val().exportStl("output/cross_spherical_gear.stl", 0.001)
monopole_gear.val().exportStl("output/monopole_gear.stl", 0.001)
