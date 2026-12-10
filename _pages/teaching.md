---
layout: archive
title: "Teaching"
permalink: /teaching/
author_profile: true
---

## Current courses

<table width="100%">
  <tbody>
    {% assign current_courses = site.teaching | where: "status", "current" | sort: "date" | reverse %}
    {% for course in current_courses %}
      <tr>
        <td width="75%" class="papertext">
          <p><strong>{{ course.code }} - {{ course.title }}</strong></p>
          <p>{{ course.semester }} | {{ course.level }} | {{ course.venue }}{% if course.team_teaching %} | Team-taught{% endif %}</p>
        </td>
        <td width="25%" align="right"><a href="{{ course.url | relative_url }}">Course details</a></td>
      </tr>
    {% endfor %}
  </tbody>
</table>

## Previous courses

<table class="teaching-table previous-courses-table" width="100%">
  <tbody>
    {% assign previous_courses = site.teaching | where: "status", "past" | sort: "date" | reverse %}
    {% for course in previous_courses %}
      <tr>
        <td width="75%" class="papertext">
          <p><strong>{{ course.code }} - {{ course.title }}</strong><br>{{ course.semester }} | {{ course.level }} | {{ course.venue }}{% if course.team_teaching %} | Team-taught{% endif %}</p>
        </td>
        <td width="25%" align="right"><a href="{{ course.url | relative_url }}">Course details</a></td>
      </tr>
    {% endfor %}
  </tbody>
</table>


## Invited trainings/workshops

<table class="teaching-table" width="100%">
  <tbody>
    <tr><td width="18%"><strong>17 Sep 2021</strong></td><td><strong>Geospatial Data for Terrestrial Ecosystem Monitoring and Hands-on Training on Extraction of Building Phenotype</strong><br><span>3rd Global Land Programme Asia Conference 2021, Hokkaido University</span></td></tr>
    <tr><td><strong>1 Dec 2020</strong></td><td><strong>Multi-temporal Land-cover Classification using Cloud Platform</strong><br><span>Knowledge Sharing Symposium on Machine Learning and Deep Learning in Geoinformatics, Hokkaido University</span></td></tr>
    <tr><td><strong>17 Dec 2019</strong></td><td><strong>Blue Carbon Mapping and Coastal Zone Studies using GEE</strong><br><span>NASA SARI Remote Sensing Land-use Change and Climate Impacts in Coastal Zone Regional Science Training, Phuket, Thailand</span></td></tr>
    <tr><td><strong>17 Sep 2019</strong></td><td><strong>Cloud-based Satellite Image Processing: Introduction to GEE</strong><br><span>5th International Conference of the Indonesian Society for Remote Sensing (ICOIRS), Bandung, Indonesia</span></td></tr>
    <tr><td><strong>15 May 2019</strong></td><td><strong>Air Quality Monitoring and Mapping with Portable Devices</strong><br><span>Suranaree University of Technology, Nakhon Ratchasima, Thailand</span></td></tr>
    <tr><td><strong>27 Apr 2019</strong></td><td><strong>Hands-on Training Session on Evaluating Three-dimensional Urban Expansion in Mega Cities in Asia</strong><br><span>4th Open Science Meeting, Global Land Programme, Bern, Switzerland</span></td></tr>
    <tr><td><strong>18 Apr 2019</strong></td><td><strong>Remote Sensing Applications using Google Earth Engine</strong><br><span>26th International Symposium on Remote Sensing - ISPRS TC-W/8 Tutorial, Taipei, Taiwan</span></td></tr>
    <tr><td><strong>2-7 May 2019</strong></td><td><strong>Citizen Science Workshop for Mapping Geolocated Individual Exposure to PM2.5 using Low-cost Devices</strong><br><span>1st IITK-UTokyo Workshop on PM2.5 Mapping using Low-cost Sensors, IIT Kanpur, India</span></td></tr>
    <tr><td><strong>3-8 Jul 2019</strong></td><td><strong>Classifying Landsat 8 Imagery using Google Earth Engine</strong><br><span>27th IIS Forum, The University of Tokyo, Tokyo, Japan</span></td></tr>
    <tr><td><strong>4 Jun 2019</strong></td><td><strong>Classifying Landsat 8 Imagery using Google Earth Engine and Demonstration of Portable PM2.5 Sensors</strong><br><span>Indian Institute of Technology-BHU, Varanasi, India</span></td></tr>
    <tr><td><strong>3-8 Jul 2018</strong></td><td><strong>Google Earth Engine for Landsat Imagery Classification</strong><br><span>26th IIS Forum, The University of Tokyo, Tokyo, Japan</span></td></tr>
  </tbody>
</table>