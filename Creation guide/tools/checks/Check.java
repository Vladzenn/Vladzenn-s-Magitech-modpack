import java.nio.file.*; import java.lang.module.ModuleDescriptor;
public class Check { public static void main(String[] a) throws Exception {
  int bad=0, n=0;
  for (String line : Files.readAllLines(Path.of(a[0]))) { String[] p=line.split("\t"); if(p.length<2) continue; n++;
    try { ModuleDescriptor.Version.parse(p[1]); } catch (Exception e) { bad++; System.out.println("BAD  "+p[0]+"  version='"+p[1]+"'  -> "+e.getMessage()); } }
  System.out.println(n+" mod versions checked, "+bad+" unparseable"); } }
