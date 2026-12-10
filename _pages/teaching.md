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

<table width="100%">
  <tbody>
    {% assign previous_courses = site.teaching | where: "status", "past" | sort: "date" | reverse %}
    {% for course in previous_courses %}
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
