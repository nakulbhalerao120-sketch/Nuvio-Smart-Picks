"""Emit a standalone Kotlin regression harness from both embedded Cloud filters."""
from pathlib import Path
print("""
data class Saved(val id:String, val name:String, val type:String, val releaseInfo:String?, val genres:List<String>)
data class FileName(val name:String)
data class Item(val name:String, val files:List<FileName>)
val allItems = listOf(Saved("1","Dune","movie","2021",listOf("Science Fiction")), Saved("2","Lost","series","2004",emptyList()))
val watchedMovieIds = setOf("1")
val watchedSeriesIds = emptySet<String>()
val savedTitles = allItems
fun isSavedWatched(entry:Saved) = entry.id in watchedMovieIds
val typeFiltered = listOf(Item("Dune.2021",emptyList()),Item("Dune.1984",emptyList()),Item("Pack",listOf(FileName("Lost.S01E01"))))
val typeFilteredItems = typeFiltered
""")
for platform, patch, query, items in [
    ("mobile","android-home-preview","trimmedQuery","typeFilteredItems"),
    ("tv","tv-library-calendar","query","typeFiltered"),
]:
    source = (Path(__file__).parent / "iptv" / (patch + ".patch")).read_text()
    lines = [s[1:].strip() for s in source.splitlines() if s.startswith(("+"," "))]
    start = next(i for i,s in enumerate(lines) if s.startswith("val tokens = "+query+".split"))
    end = lines.index("(parentMatches || matchesCloudTags(file.name))", start)
    print(f"fun {platform}({query}:String):List<Item> {{")
    for line in lines[start:end+1]:
        print(("return " if line.startswith(items+".filter") else "") + line)
    print("} } }")
print("""
fun main(){
    for (search in listOf(::mobile, ::tv)) {
        check(search("#movie #watched #genre:science-fiction #year:2021").single().name=="Dune.2021")
        check(search("#series #unwatched").single().name=="Pack")
        check(search("#movie #unwatched").isEmpty())
        check(search("Dune 1984").single().name=="Dune.1984")
        check(search("Dune #year:1984").isEmpty())
    }
}
""")
