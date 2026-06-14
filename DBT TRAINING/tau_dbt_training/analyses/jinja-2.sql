{%- set apples = ["Gala","Red Delicious","Fuji","McIntosh","Honeycrisp"] -%}

{% for apple in apples %}
    {% if apple != "Fuji" %}
       {{ apple }}
    {% else %}
        I really hate {{ apple }}
    {% endif %}
{% endfor %}