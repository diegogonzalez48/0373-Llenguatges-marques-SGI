<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="html" encoding="UTF-8" doctype-system="about:legacy-compat"/>
  <xsl:strip-space elements="*"/>

  <!-- Paràmetre: es pot canviar des de fora -->
  <xsl:param name="categoria"/>

  <xsl:template match="/cataleg">
    <html lang="ca">
      <head>
        <title>Catàleg de <xsl:value-of select="@proveidor"/></title>
      </head>
      <body>
        <h1>Catàleg de <xsl:value-of select="@proveidor"/></h1>
        <table>
          <tr><th>Ref.</th><th>Nom</th><th>Preu</th><th>Estoc</th></tr>
          <xsl:apply-templates select="producte[$categoria = '' or @categoria = $categoria]">
            <xsl:sort select="preu" data-type="number" order="descending"/>
          </xsl:apply-templates>
        </table>
      </body>
    </html>
  </xsl:template>

  <xsl:template match="producte">
    <tr>
      <td><xsl:value-of select="@ref"/></td>
      <td><xsl:value-of select="nom"/></td>
      <td><xsl:value-of select="format-number(preu, '0.00')"/> €</td>
      <td>
        <xsl:choose>
          <xsl:when test="estoc = 0">esgotat</xsl:when>
          <xsl:otherwise><xsl:value-of select="estoc"/></xsl:otherwise>
        </xsl:choose>
      </td>
    </tr>
  </xsl:template>
</xsl:stylesheet>
