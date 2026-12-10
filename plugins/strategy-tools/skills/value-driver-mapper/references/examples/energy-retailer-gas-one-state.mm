<map version="freeplane 1.12.1">
<!--Open in Freeplane (free): https://www.freeplane.org-->
<node TEXT="EBIT: gas retail, one state ($)" ID="ID_1">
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
 <node TEXT="EBIT: residential gas ($)" ID="ID_2" POSITION="bottom_or_right">
  <node TEXT="EBIT / NMI p.a. ($)" ID="ID_3">
   <node TEXT="Avg. GM / NMI p.a. ($)" ID="ID_4">
    <node TEXT="Avg. Fixed Rev (Supply Charges) / NMI p.a. ($)" ID="ID_5" BACKGROUND_COLOR="#cccccc">
    </node>
    <node TEXT="- Avg. Fixed COGS (Supply Costs) / NMI p.a. ($)" ID="ID_6" BACKGROUND_COLOR="#cccccc">
    </node>
    <node TEXT="+ Avg. Variable Rev (Step 1) / NMI p.a. ($)" ID="ID_7" BACKGROUND_COLOR="#ffccff">
     <node TEXT="Avg. Price (Step 1) ($ / MJ)" ID="ID_8" BACKGROUND_COLOR="#ffccff">
     </node>
     <node TEXT="X Avg. Consumption (Step 1) / NMI p.a. (MJ / NMI)" ID="ID_9" BACKGROUND_COLOR="#ffccff">
     </node>
    </node>
    <node TEXT="+ Avg. Variable Rev (Step 2) / NMI p.a. ($)" ID="ID_10" BACKGROUND_COLOR="#ffccff">
     <node TEXT="Avg. Price (Step 2) ($ / MJ)" ID="ID_11" BACKGROUND_COLOR="#ffccff">
     </node>
     <node TEXT="X Avg. Consumption (Step 2) / NMI p.a. (MJ / NMI)" ID="ID_12" BACKGROUND_COLOR="#ffccff">
     </node>
    </node>
    <node TEXT="+ Avg. Variable Rev (Step 3) / NMI p.a. ($)" ID="ID_13" BACKGROUND_COLOR="#ffccff">
     <node TEXT="Avg. Price (Step 3) ($ / MJ)" ID="ID_14" BACKGROUND_COLOR="#ffccff">
     </node>
     <node TEXT="X Avg. Consumption (Step 3) / NMI p.a. (MJ / NMI)" ID="ID_15" BACKGROUND_COLOR="#ffccff">
     </node>
    </node>
    <node TEXT="- Avg. Variable COGS / NMI p.a. ($)" ID="ID_16" BACKGROUND_COLOR="#ffccff">
     <node TEXT="[ Avg. Energy Transfer Price ($ / MJ)" ID="ID_17" BACKGROUND_COLOR="#ffccff">
     </node>
     <node TEXT="+ Avg. Network Costs Variable ($ / MJ)" ID="ID_18" BACKGROUND_COLOR="#ffccff">
     </node>
     <node TEXT="+ Avg. Enviro Costs ($ / MJ)" ID="ID_19" BACKGROUND_COLOR="#ffccff">
     </node>
     <node TEXT="+ Avg. ACCU Costs ($ / MJ)" ID="ID_20" BACKGROUND_COLOR="#ffccff">
     </node>
     <node TEXT="+ Avg. Market Costs ($ / MJ)" ID="ID_21" BACKGROUND_COLOR="#ffccff">
      <node TEXT="Avg. Pool Costs ($ / MJ)" ID="ID_22" BACKGROUND_COLOR="#ffccff">
      </node>
      <node TEXT="+ Avg. Ancillary Costs ($ / MJ)" ID="ID_23" BACKGROUND_COLOR="#ffccff">
      </node>
     </node>
     <node TEXT="+ Avg. Metering Costs ($ / MJ) ]" ID="ID_24" BACKGROUND_COLOR="#ffccff">
     </node>
     <node TEXT="X Avg. Consumption / NMI p.a. (MJ / NMI)" ID="ID_25" BACKGROUND_COLOR="#ffccff">
     <font BOLD="true" ITALIC="true"/>
     </node>
    </node>
   </node>
   <node TEXT="- Avg. OPEX / NMI p.a. ($)" ID="ID_26">
    <node TEXT="Avg. CTA / NMI p.a. ($)" ID="ID_27" BACKGROUND_COLOR="#ffcccc">
     <node TEXT="Avg. Attributable Acq. Marketing Costs p.a. / NMI ($ / NMI)" ID="ID_28">
     </node>
     <node TEXT="+ Avg. Non-Attributable Acq. Marketing Costs p.a. / NMI ($ / NMI)" ID="ID_29" BACKGROUND_COLOR="#ffcccc">
     </node>
     <node TEXT="+ Avg. Channel Costs (incl. Commission) p.a. / NMI ($ / NMI)" ID="ID_30">
     </node>
    </node>
    <node TEXT="+ Avg. CTS / NMI p.a. ($)" ID="ID_31" BACKGROUND_COLOR="#ffcccc">
     <node TEXT="Avg. Attributable Ret. Marketing Costs p.a. / NMI, by state ($ / NMI)" ID="ID_32">
     </node>
     <node TEXT="+ Avg. Non-Attributable Ret. Marketing Costs p.a. / NMI ($ / NMI)" ID="ID_33">
     </node>
     <node TEXT="+ Retailing Cost / NMI p.a. ($)" ID="ID_34" BACKGROUND_COLOR="#ffcccc">
     </node>
    </node>
    <node TEXT="+ Avg. B&amp;DDE / NMI p.a. ($)" ID="ID_35" BACKGROUND_COLOR="#ffcccc">
    </node>
   </node>
  </node>
  <node TEXT="X No. of NMIs (#)" ID="ID_36">
   <node TEXT="No. of NMIs - SO (#)" ID="ID_37">
   </node>
   <node TEXT="+ No. of NMIs - Disc (#)" ID="ID_38">
   </node>
   <node TEXT="+ No. of NMIs - Leg. (#)" ID="ID_39">
   </node>
   <node TEXT="+ No. of NMIs - Acq. (#)" ID="ID_40">
   </node>
  </node>
 </node>
 <node TEXT="+ EBIT: sME gas ($)" ID="ID_41" POSITION="bottom_or_right">
 <font BOLD="false" ITALIC="true"/>
 </node>
 <node TEXT="+ EBIT: new energy products ($)" ID="ID_42" POSITION="bottom_or_right">
 <font BOLD="false" ITALIC="true"/>
 </node>
</node>
</map>
