def moveFingers(motion_service):
    # Arms motion from user have always the priority than walk arms motion
    JointNames = ["LHand", "RHand", "LWristYaw", "RWristYaw"]
    deg_to_rad = 0.017453
    Arm1 = [0, 0, 0, 0]
    Arm1 = [x * deg_to_rad for x in Arm1]

    Arm2 = [50, 50, 0, 0]
    Arm2 = [x * deg_to_rad for x in Arm2]

    pFractionMaxSpeed = 0.8

    motion_service.angleInterpolationWithSpeed(JointNames, Arm1, pFractionMaxSpeed)
    motion_service.angleInterpolationWithSpeed(JointNames, Arm2, pFractionMaxSpeed)
    motion_service.angleInterpolationWithSpeed(JointNames, Arm1, pFractionMaxSpeed)


def turnHead(motion_service, angle_degrees=0):
    """Turn head to specified angle in degrees"""
    JointNames = ["HeadYaw"]
    deg_to_rad = 0.017453
    Angles = [angle_degrees * deg_to_rad]
    
    pFractionMaxSpeed = 1.0
    # motion_service.wakeUp()
    motion_service.setStiffnesses("Head", 1.0)
    motion_service.angleInterpolationWithSpeed(JointNames, Angles, pFractionMaxSpeed)
