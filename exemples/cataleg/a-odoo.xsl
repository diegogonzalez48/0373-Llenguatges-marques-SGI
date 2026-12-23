<?xml version="1.0" encoding="UTF-8"?>
<!-- De cataleg.xml al CSV que importa Odoo (A7) -->
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="text" encoding="UTF-8"/>

  <xsl:template match="/cataleg">
    <xsl:text>id,default_code,name,list_price,is_storable&#10;</xsl:text>
    <xsl:apply-templates select="producte"/>
  </xsl:template>

  <xsl:template match="producte">
    <xsl:value-of select="concat('montseny_', translate(@ref, '-', '_'), ',', @ref, ',')"/>
    <xsl:call-template name="camp"><xsl:with-param name="text" select="nom"/></xsl:call-template>
    <xsl:value-of select="concat(',', preu, ',1&#10;')"/>
  </xsl:template>

  <!-- Camp de text: entre cometes, i les cometes de dins, dobles (RFC 4180) -->
  <xsl:template name="camp">
    <xsl:param name="text"/>
    <xsl:text>"</xsl:text>
    <xsl:call-template name="dobla"><xsl:with-param name="t" select="normalize-space($text)"/></xsl:call-template>
    <xsl:text>"</xsl:text>
  </xsl:template>

  <xsl:template name="dobla">
    <xsl:param name="t"/>
    <xsl:choose>
      <xsl:when test="contains($t, '&quot;')">
        <xsl:value-of select="concat(substring-before($t, '&quot;'), '&quot;&quot;')"/>
        <xsl:call-template name="dobla"><xsl:with-param name="t" select="substring-after($t, '&quot;')"/></xsl:call-template>
      </xsl:when>
      <xsl:otherwise><xsl:value-of select="$t"/></xsl:otherwise>
    </xsl:choose>
  </xsl:template>
</xsl:stylesheet>
