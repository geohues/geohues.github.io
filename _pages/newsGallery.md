---
permalink: /news/
title: "News"
layout: archive
author_profile: true
---

<div class="news-gallery">
  {% assign sorted_news = site.data.news | sort: "date" | reverse %}
  {% for item in sorted_news %}
    <article class="news-item">
      <div class="news-item__content">
        <h2 class="news-item__title">{{ item.date | date: "%Y/%b/%d" }} - {{ item.title }}</h2>

        {% if item.images %}
          <div class="news-item__images{% if item.images.size == 1 %} news-item__images--single{% elsif item.images.size == 2 %} news-item__images--two{% endif %}">
            {% for image in item.images %}
              <img src="{{ image | relative_url }}" alt="{{ item.image_alt | default: item.title }}" loading="lazy">
            {% endfor %}
          </div>
        {% endif %}

        {% if item.summary %}
          <p class="news-item__summary">{{ item.summary }}</p>
        {% endif %}

        {% if item.link or item.links %}
          <p class="news-item__links">
            {% if item.link %}
              <a href="{{ item.link }}">More information</a>
            {% endif %}
            {% for link in item.links %}
              <a href="{{ link.url }}">{{ link.label }}</a>
            {% endfor %}
          </p>
        {% endif %}
      </div>
    </article>
  {% endfor %}
</div>
