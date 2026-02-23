# This script is executed the first time the script node computes, or the next time
# it computes after this script is modified or the 'Reset' button is pressed.
#
# The following callback functions may be defined in this script:
#     setup(db): Called immediately after this script is executed
#     compute(db): Called every time the node computes (should always be defined)
#     cleanup(db): Called when the node is deleted or the reset button is pressed
# Available variables:
#    db: og.Database The node interface - attributes are exposed in a namespace like db.inputs.foo and db.outputs.bar.
#                    Use db.log_error, db.log_warning to report problems in the compute function.
#    og: The omni.graph.core module


def setup(db: og.Database):
    from fmpy import read_model_description, extract
    from fmpy.fmi2 import FMU2Slave
    
    
    fmu_filename = 'HySim.fmu'
    start_time = 0.0
    db.internal_state.step_size = 1e-3
    
    model_description = read_model_description(fmu_filename)
    vrs = {}
    for variable in model_description.modelVariables:
        vrs[variable.name] = variable.valueReference
    db.internal_state.valvePos = vrs['valvePos']
    db.internal_state.strokeOut = vrs['stroke']
    
    db.internal_state.unzipdir = extract(fmu_filename)
    db.internal_state.fmu = FMU2Slave(guid=model_description.guid,
                    unzipDirectory=db.internal_state.unzipdir,
                    modelIdentifier=model_description.coSimulation.modelIdentifier,
                    instanceName='instance1')
    
    db.internal_state.fmu.instantiate()
    db.internal_state.fmu.setupExperiment(startTime=start_time)
    db.internal_state.fmu.enterInitializationMode()
    db.internal_state.fmu.exitInitializationMode()
    db.internal_state.time = start_time


def cleanup(db: og.Database):
    import shutil
    db.internal_state.fmu.terminate()
    db.internal_state.fmu.freeInstance()
    shutil.rmtree(db.internal_state.unzipdir, ignore_errors=True)


def compute(db: og.Database):
    for i in range(16):
        inp = db.inputs.valvePosIn
        db.internal_state.fmu.setReal([db.internal_state.valvePos],[inp])
        db.internal_state.fmu.doStep(currentCommunicationPoint=db.internal_state.time, communicationStepSize=db.internal_state.step_size)
        db.internal_state.time += db.internal_state.step_size
        out = db.internal_state.fmu.getReal([db.internal_state.strokeOut])
        db.outputs.stroke = out[0]
    return True