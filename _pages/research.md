---
layout: archive
title: "Research at GeoHUES lab"
permalink: /research/
author_profile: true
---

 
 
 We develop remote sensing and geospatial techniques and exploit them for investigating human-environment interactions pertaining to the nexus of land-use activities, environment and human impacts. We investigate driving mechanisms of land-use change and consequence of land-use changes on the environment. This involves characterizing spatio-temporal urban-rural land-use morphology, developing dynamic top-down and bottom-up air pollution emission inventories, and assessing human health impacts as shown in below. <br>
 Our research spans multiple data modalities such as space-borne optical and SAR sensors, UAV-borne sensors, low-cost air quality monitoring sensors and social sensing with process-based models. A portion of research is also dedicated towards infrastructure monitoring. 



<p align="center">
   <img src="../images/research-flow.png" width="500" height="400">
</p>


 Research Directions:
1. Land-use change: Characteristics of volumetric urban growth, building functions as well as rural land-use change. How are these shaped by socio-economic drivers?
2. Environmental impact: Spatio-temporal variations of pollutants, trace gas concentrations and emissions? How physical land-processes regluate this? 
3. Health impacts: Environmental and socio-economic factors influencing individual exposure and vulnerability? Modelling acute and chronic exposure/impacts by combining satellite and portable sensors measurements.
4. Infrastructure monitoring: What is the impact of environment on infrastructure health and safety? <br>

 <p align="center">
   <img src="../images/lab-summary.jpg" width="700" height="650"> 
</p>
*Figure 1. Summary of current research activity being undertaken at GeoHUES lab (2026-27).*


Direction 1. Characterizing urban-rural land-use changes 
===


<p align="center">
    <img src="../images/researchdirection1.png" width="600" height="500">
</p>




<hr>
<table width="100%">
  <tbody>
    {% assign land_use_projects = site.data.research | where: "category", "land-use" %}
    {% for project in land_use_projects %}
      <tr>
        <td width="40%"><img src="{{ project.image | relative_url }}" width="200" height="140" class="papericon" alt="{{ project.title }}"></td>
        <td width="60%" class="papertext">
          <p><strong>{{ project.title }}</strong></p>
          {% for link in project.links %}<a href="{{ link.url }}">[{{ link.label }}]</a>{% endfor %}
        </td>
      </tr>
    {% endfor %}
  </tbody>
</table>
<br>



Direction 2. Modelling bottom-up and top-down environmental impacts
===
<p align="center">
<img src="../images/researchdirection2.png" width="500" height="600">
</p>




<hr>
<table width="100%">
  <tbody>
    {% assign environment_projects = site.data.research | where: "category", "environment" %}
    {% for project in environment_projects %}
      <tr>
        <td width="40%"><img src="{{ project.image | relative_url }}" width="200" height="140" class="papericon" alt="{{ project.title }}"></td>
        <td width="60%" class="papertext">
          <p><strong>{{ project.title }}</strong></p>
          {% for link in project.links %}<a href="{{ link.url }}">[{{ link.label }}]</a>{% endfor %}
        </td>
      </tr>
    {% endfor %}
  </tbody>
</table>
<br>






Direction 3. Mapping human exposure and health risk
===

<p align="center">
<img src="../images/researchdirection3.png" width="500" height="400">
</p>


<hr>
<table width="100%">
  <tbody>
    {% assign health_projects = site.data.research | where: "category", "health" %}
    {% for project in health_projects %}
      <tr>
        <td width="40%"><img src="{{ project.image | relative_url }}" width="200" height="140" class="papericon" alt="{{ project.title }}"></td>
        <td width="60%" class="papertext">
          <p><strong>{{ project.title }}</strong></p>
          {% for link in project.links %}<a href="{{ link.url }}">[{{ link.label }}]</a>{% endfor %}
        </td>
      </tr>
    {% endfor %}
  </tbody>
</table>
<br>



Direction 4. Infrastructure health monitoring
===

<hr>
<table width="100%">
  <tbody>
    {% assign infrastructure_projects = site.data.research | where: "category", "infrastructure" %}
    {% for project in infrastructure_projects %}
      <tr>
        <td width="40%"><img src="{{ project.image | relative_url }}" width="200" height="140" class="papericon" alt="{{ project.title }}"></td>
        <td width="60%" class="papertext">
          <p><strong>{{ project.title }}</strong></p>
          {% for link in project.links %}<a href="{{ link.url }}">[{{ link.label }}]</a>{% endfor %}
        </td>
      </tr>
    {% endfor %}
  </tbody>
</table>
<br>