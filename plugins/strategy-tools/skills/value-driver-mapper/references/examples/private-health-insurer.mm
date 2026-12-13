<map version="freeplane 1.12.1">
<!--Open in Freeplane (free): https://www.freeplane.org-->
<node TEXT="EBIT for a private health insurer ($)" ID="ID_1">
<hook NAME="MapStyle">
<properties show_icon_for_attributes="true" fit_to_viewport="false"/>
<map_styles>
<stylenode LOCALIZED_TEXT="styles.root_node" STYLE="oval" UNIFORM_SHAPE="true" VGAP_QUANTITY="24 pt">
<font SIZE="24"/>
<stylenode LOCALIZED_TEXT="styles.predefined" POSITION="bottom_or_right" STYLE="bubble">
<stylenode LOCALIZED_TEXT="default" ID="ID_style_default" COLOR="#000000" STYLE="bubble" NUMBERED="false" TEXT_ALIGN="LEFT" MAX_WIDTH="40 mm" MIN_WIDTH="40 mm" BORDER_WIDTH="1 px" BORDER_COLOR="#808080">
<font NAME="Segoe UI Light" SIZE="10" BOLD="false" ITALIC="false"/>
<edge COLOR="#808080" WIDTH="1" DASH="SOLID"/>
</stylenode>
</stylenode>
<stylenode LOCALIZED_TEXT="styles.AutomaticLayout" POSITION="bottom_or_right" STYLE="bubble">
<stylenode LOCALIZED_TEXT="AutomaticLayout.level.root" COLOR="#000000" BACKGROUND_COLOR="#66ff66" STYLE="bubble"><font SIZE="10"/></stylenode>
<stylenode LOCALIZED_TEXT="AutomaticLayout.level,1" COLOR="#000000" BACKGROUND_COLOR="#0099ff" STYLE="bubble"><font SIZE="10"/></stylenode>
<stylenode LOCALIZED_TEXT="AutomaticLayout.level,2" COLOR="#000000" BACKGROUND_COLOR="#66ccff" STYLE="bubble"><font SIZE="10"/></stylenode>
<stylenode LOCALIZED_TEXT="AutomaticLayout.level,3" COLOR="#000000" BACKGROUND_COLOR="#b3e0ff" STYLE="bubble"><font SIZE="10"/></stylenode>
<stylenode LOCALIZED_TEXT="AutomaticLayout.level,4" COLOR="#000000" BACKGROUND_COLOR="#e0f2ff" STYLE="bubble"><font SIZE="10"/></stylenode>
<stylenode LOCALIZED_TEXT="AutomaticLayout.level,5" COLOR="#000000" BACKGROUND_COLOR="#ffffff" STYLE="bubble"><font SIZE="10"/></stylenode>
</stylenode>
</stylenode>
</map_styles>
</hook>
<hook NAME="accessories/plugins/AutomaticLayout.properties" VALUE="ALL"/>
 <node TEXT="Operational EBIT ($)" ID="ID_2" POSITION="bottom_or_right">
  <node TEXT="EBIT / policy ($)" ID="ID_3">
   <node TEXT="Avg. premium / policy ($)" ID="ID_4">
    <node TEXT="Previous avg. premium / policy ($)" ID="ID_5">
    </node>
    <node TEXT="X [ 1 + government-approved premium increase (%) ]" ID="ID_6">
    <richcontent TYPE="NOTE"><html><head/><body><p>Regulated pricing: the regulator approves the increase each year.</p></body></html></richcontent>
    </node>
   </node>
   <node TEXT="- Avg. claims / policy ($)" ID="ID_7">
   </node>
   <node TEXT="- Avg. management overheads / policy ($)" ID="ID_8">
   </node>
   <node TEXT="+ Net risk equalisation / policy (+/-) ($)" ID="ID_9">
   <richcontent TYPE="NOTE"><html><head/><body><p>Risk equalisation can be paid or received, so the sign can go either way.</p></body></html></richcontent>
   </node>
  </node>
  <node TEXT="X No. of policies (#)" ID="ID_10">
   <node TEXT="Current no. of policies (#)" ID="ID_11">
   </node>
   <node TEXT="+ New policies acquired (#)" ID="ID_12">
    <node TEXT="Total addressable market (TAM), excluding current customers (#)" ID="ID_13">
     <node TEXT="Residents subject to the surcharge (#)" ID="ID_14">
      <node TEXT="Population (#)" ID="ID_15">
      </node>
      <node TEXT="X Share above the age and income thresholds that trigger the surcharge (%)" ID="ID_16">
      <richcontent TYPE="NOTE"><html><head/><body><p>Thresholds are illustrative; the rule changes.</p></body></html></richcontent>
      </node>
     </node>
     <node TEXT="+ Non-residents (#)" ID="ID_17">
      <node TEXT="Current non-residents (#)" ID="ID_18">
      </node>
      <node TEXT="+ Approved working visas (#)" ID="ID_19">
      </node>
     </node>
    </node>
    <node TEXT="X Proportion aware (channel share of voice) (%)" ID="ID_20">
    </node>
    <node TEXT="X Proportion interested (click-through) (%)" ID="ID_21">
    </node>
    <node TEXT="X Sales conversion (%)" ID="ID_22">
    </node>
   </node>
   <node TEXT="- Policy churn (#)" ID="ID_23">
   </node>
   <node TEXT="- Policy closures (#)" ID="ID_24">
   </node>
  </node>
 </node>
 <node TEXT="+ Investment EBIT ($)" ID="ID_25" POSITION="bottom_or_right">
 <font BOLD="false" ITALIC="true"/>
 </node>
</node>
</map>
