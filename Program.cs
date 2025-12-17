using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Runtime.Serialization.Formatters.Binary;
using System.Text.RegularExpressions;
using System.IO;
using System.Xml;
using System.Net;
using System.Data.SqlClient;


namespace iICE_Edit_Rule_Parser
{
    class Program
    {
        static void Main(string[] args)
        {
            // Create IICE Object
            Iice iiceobj = new Iice();

            if (args.Contains("/8"))
            {
                iiceobj.ExportCompleteLot();
            }
            else
            {
                //Run the Export Import Utility
                iiceobj.RunExportImportUtility();
            }

        }
    }
}
