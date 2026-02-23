# Hydraulic Cylinder (DMU)
---
<img width="555" height="405" alt="image" src="https://github.com/user-attachments/assets/a205942f-3710-42ac-99b6-c44eeb1eec39" />

## Table of Contents

[Project Description](#pd)  
[What is in the repo](#repo)  
[Useful links](#links)  
[Demo Video](#demo)  


<a name="pd"/>

### Project Description

A digital twin of hydraulic actuator (hydraulic cylinder) is simulated in NVIDIA Omniverse. The simple CAD components and assemblies are created in Onshape.
Physx in Omniverse provides generic physics related to inertia, gravity and mechanical joints (including stiffness and damping). A hydraulic circuit model for 
controlling the cylinder actuation is also created in MATLAB/Simulink (simscape). This hydraulic model runs in co-simulation (using FMU) inside the omniverse in open-loop providing 
cylinder rod displacement to the 3D model.

<a name="repo"/>

### What is in the repo

<ol>
  <li>fmu.py</li>
  Provides a python code that runs in a python script node of omnigraph inside the omniverse.
  <li>cad.usd</li></li>
  sub-layer that contains the CAD (3D model) descriptions (including appearances)
  <li>main.usd</li>
  This layer sets up the main scene. It calls cad.usd sub layer and is used for pyhsics rigging.
  <li>TestBench.jt</li>
  Onshape CAD export of hydraulic cylinder and bench assembly.
  <li>leverAssy.jt</li>
  Onshape CAD export of lever (switch) for expanding and retracting the hydraulic cylinder.
  <li>HySim.fmu</li>
  Funcitonal mock-up unit of a simple hydraulic behaviour model exported from MATLAB/Simulink (Simscape). Contains hydraulic components such as directional valve, displacement pump, tank, double acting cylinder and relief valve.
</ol>

<a name="links"/>

### Useful links

- <https://fmpy.readthedocs.io/en/latest/>
- <https://developer.nvidia.com/omniverse?sortBy=developer_learning_library%2Fsort%2Ffeatured_in.omniverse%3Adesc%2Ctitle%3Aasc>

<a name="demo"/>

### Demo Video


https://github.com/user-attachments/assets/677add6f-4dff-4878-8c92-de1b3349aed1

